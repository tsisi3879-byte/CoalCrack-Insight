"""Run SegFormer-RDA prediction followed by the DigitalRock crack analysis."""

from __future__ import annotations

import argparse
import contextlib
import importlib
import json
import math
import os
import sys
from pathlib import Path
from typing import Any

from PIL import Image


SUPPORTED_IMAGE_EXTENSIONS = {".bmp", ".dib", ".png", ".jpg", ".jpeg", ".tif", ".tiff"}


def parse_args() -> argparse.Namespace:
    project_dir = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(
        description="Segment cracks with SegFormer-RDA and calculate crack parameters with DigitalRock."
    )
    parser.add_argument("--input", required=True, type=Path, help="An image file or a directory of images.")
    parser.add_argument(
        "--output",
        type=Path,
        default=project_dir / "result" / "crack_parameter_analysis",
        help="Directory for binary masks and per-image analysis JSON files.",
    )
    parser.add_argument(
        "--weights",
        type=Path,
        default=project_dir / "logs_improve" / "best_epoch_weights.pth",
        help="SegFormer-RDA model checkpoint.",
    )
    parser.add_argument("--phi", default="b2", choices=["b0", "b1", "b2", "b3", "b4", "b5"])
    parser.add_argument("--num-classes", type=int, default=2)
    parser.add_argument("--device", default="auto", choices=["auto", "cpu", "cuda"])
    parser.add_argument("--recursive", action="store_true", help="Search input directories recursively.")
    parser.add_argument(
        "--digitalrock-path",
        type=Path,
        help="Directory containing digitalrock.py or the digitalrock package.",
    )
    parser.add_argument("--digitalrock-module", default="digitalrock")
    parser.add_argument("--min-len", type=float, default=2.0)
    parser.add_argument(
        "--show-image-results",
        action="store_true",
        help="Save DigitalRock topology and crack diagnostic plots beside each JSON result. GUI windows stay closed.",
    )
    parser.add_argument("--show-cluster-results", action="store_true")
    parser.add_argument("--show-crack-results", action="store_true")
    parser.add_argument("--show-statistics", action="store_true")
    return parser.parse_args()


def collect_images(input_path: Path, recursive: bool, output_path: Path) -> list[Path]:
    input_path = input_path.expanduser().resolve()
    output_path = output_path.expanduser().resolve()
    if input_path.is_file():
        if input_path.suffix.lower() not in SUPPORTED_IMAGE_EXTENSIONS:
            raise ValueError(f"Unsupported input image type: {input_path.suffix}")
        return [input_path]
    if not input_path.is_dir():
        raise FileNotFoundError(f"Input path does not exist: {input_path}")

    candidates = input_path.rglob("*") if recursive else input_path.iterdir()
    images = [
        path.resolve()
        for path in candidates
        if path.is_file()
        and path.suffix.lower() in SUPPORTED_IMAGE_EXTENSIONS
        and output_path not in path.resolve().parents
    ]
    return sorted(images)


def import_digitalrock(module_name: str, module_path: Path | None) -> Any:
    if module_path is not None:
        resolved_module_path = module_path.expanduser().resolve()
        if not resolved_module_path.is_dir():
            raise NotADirectoryError(f"DigitalRock module directory does not exist: {resolved_module_path}")
        sys.path.insert(0, str(resolved_module_path))

    try:
        module = importlib.import_module(module_name)
    except ModuleNotFoundError as error:
        if error.name == module_name.split(".")[0]:
            raise ModuleNotFoundError(
                f"Cannot import '{module_name}'. Put digitalrock.py or its package on PYTHONPATH, "
                "or pass --digitalrock-path with its parent directory."
            ) from error
        raise

    digitalrock_class = getattr(module, "DigitalRock", None)
    if digitalrock_class is None:
        raise AttributeError(f"Module '{module_name}' does not define DigitalRock.")
    return digitalrock_class()


def to_jsonable(value: Any) -> Any:
    """Convert common NumPy and Python result structures to JSON-compatible values."""
    try:
        import numpy as np
    except ImportError:
        np = None

    if value is None or isinstance(value, (str, bool, int)):
        return value
    if isinstance(value, float):
        return value if math.isfinite(value) else None
    if isinstance(value, Path):
        return str(value)
    if np is not None:
        if isinstance(value, np.ndarray):
            return to_jsonable(value.tolist())
        if isinstance(value, np.generic):
            return to_jsonable(value.item())
    if isinstance(value, dict):
        return {str(key): to_jsonable(item) for key, item in value.items()}
    if isinstance(value, (list, tuple, set)):
        return [to_jsonable(item) for item in value]
    if hasattr(value, "to_dict") and callable(value.to_dict):
        return to_jsonable(value.to_dict())
    if hasattr(value, "__dict__"):
        return to_jsonable(vars(value))
    return repr(value)


def relative_image_path(image_path: Path, input_path: Path) -> Path:
    if input_path.is_file():
        return Path(image_path.name)
    return image_path.relative_to(input_path)


def write_binary_mask(class_mask: Any, output_path: Path) -> None:
    import numpy as np

    # DigitalRock applies THRESH_BINARY followed by bitwise_not by default,
    # so it expects dark crack pixels on a white background.
    binary_mask = np.where(np.asarray(class_mask) == 0, 255, 0).astype(np.uint8)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(binary_mask, mode="L").save(output_path, format="TIFF")


def configure_digitalrock_for_batch(digitalrock: Any, save_figures: bool) -> tuple[Any, Any]:
    """Save DigitalRock's diagnostic figures without opening GUI windows."""
    import cv2
    import matplotlib.pyplot as plt

    original_imwrite = cv2.imwrite

    def unicode_safe_imwrite(filename, image, params=None):
        extension = Path(str(filename)).suffix or ".png"
        encode_parameters = [] if params is None else params
        success, encoded = cv2.imencode(extension, image, encode_parameters)
        if success:
            destination = Path(filename)
            if not destination.is_absolute():
                destination = Path.cwd() / destination
            destination.write_bytes(encoded.tobytes())
        return bool(success)

    def save_figure_without_display(save_name="DigitalRock", save_dpi=300, show_time=4):
        if not plt.get_fignums():
            return
        if save_figures and save_name:
            plt.savefig(f"{save_name}.pdf")
            plt.savefig(f"{save_name}.png", dpi=save_dpi, bbox_inches="tight")
        plt.close("all")

    digitalrock.plot_show_save = save_figure_without_display
    digitalrock_module = sys.modules[type(digitalrock).__module__]
    digitalrock_module.cv2.imwrite = unicode_safe_imwrite
    return cv2, original_imwrite


def analyze_mask(
    digitalrock: Any,
    mask_path: Path,
    min_len: float,
    show_image_results: bool,
    show_cluster_results: bool,
    show_crack_results: bool,
    show_statistics: bool,
) -> dict[str, Any]:
    import numpy as np

    with Image.open(mask_path) as mask_image:
        mask_array = np.asarray(mask_image.convert("L"), dtype=np.uint8)
    # DigitalRock currently builds `colortypes_list` only in its
    # show_imagei_results branch, then reads it after that branch. Keep this
    # branch enabled and replace its display routine with a file-only saver.
    image_cracks_infos, image_topological_nodes, nodes_num_list, topological_parameters, branch_types = (
        digitalrock.get_cracks_infos_for_imagei(
            imagei=mask_array,
            show_imagei_results=True,
            show_clusteri_results=show_cluster_results,
            show_cracki_results=show_crack_results,
        )
    )
    crack_statistics, crack_vectors = digitalrock.get_cracks_vectors_statistical_dict(
        image_cracks_infos,
        image_topological_nodes,
        min_len=min_len,
        show=show_statistics,
    )
    return {
        "imagei_cracks_infos_dict": image_cracks_infos,
        "imagei_topological_nodes_dict": image_topological_nodes,
        "nodes_num_list": nodes_num_list,
        "topological_paras_dict": topological_parameters,
        "branchtypes_dict": branch_types,
        "cracks_statistical_results": crack_statistics,
        "cracks_vectors_results": crack_vectors,
        "diagnostic_images_requested": show_image_results,
    }


def run() -> int:
    args = parse_args()
    input_path = args.input.expanduser().resolve()
    output_path = args.output.expanduser().resolve()
    weights_path = args.weights.expanduser().resolve()
    if input_path.is_dir() and output_path == input_path:
        raise ValueError("Output directory must differ from the input directory.")
    if not weights_path.is_file():
        raise FileNotFoundError(f"Model weights do not exist: {weights_path}")
    if args.num_classes < 2:
        raise ValueError("--num-classes must be at least 2 for background and crack classes.")

    image_paths = collect_images(input_path, args.recursive, output_path)
    if not image_paths:
        raise FileNotFoundError(f"No supported images found under {input_path}")

    digitalrock = import_digitalrock(args.digitalrock_module, args.digitalrock_path)
    cv2_module, original_imwrite = configure_digitalrock_for_batch(
        digitalrock, args.show_image_results or args.show_statistics
    )

    import torch

    from segformer import SegFormer_Segmentation

    if args.device == "cuda" and not torch.cuda.is_available():
        raise RuntimeError("CUDA was requested, but PyTorch cannot access a CUDA device.")
    use_cuda = args.device == "cuda" or (args.device == "auto" and torch.cuda.is_available())
    predictor = SegFormer_Segmentation(
        model_path=str(weights_path),
        num_classes=args.num_classes,
        phi=args.phi,
        cuda=use_cuda,
        mix_type=1,
    )
    summary: dict[str, Any] = {
        "input": str(input_path),
        "output": str(output_path),
        "weights": str(weights_path),
        "model": {"phi": args.phi, "num_classes": args.num_classes, "device": str(predictor.device)},
        "digitalrock_module": args.digitalrock_module,
        "min_len": args.min_len,
        "images_found": len(image_paths),
        "succeeded": [],
        "failed": [],
    }

    for image_path in image_paths:
        relative_path = relative_image_path(image_path, input_path)
        mask_name = f"{relative_path.name}_mask.tif"
        mask_path = output_path / "masks" / relative_path.with_name(mask_name)
        analysis_path = output_path / "analysis" / relative_path.with_name(f"{relative_path.name}.json")
        try:
            with Image.open(image_path) as source_image:
                class_mask = predictor.predict_mask(source_image)
            write_binary_mask(class_mask, mask_path)
            analysis_path.parent.mkdir(parents=True, exist_ok=True)
            current_dir = Path.cwd()
            try:
                os.chdir(analysis_path.parent)
                result = analyze_mask(
                    digitalrock,
                    mask_path,
                    args.min_len,
                    args.show_image_results,
                    args.show_cluster_results,
                    args.show_crack_results,
                    args.show_statistics,
                )
            finally:
                os.chdir(current_dir)
            with analysis_path.open("w", encoding="utf-8") as handle:
                json.dump(to_jsonable(result), handle, ensure_ascii=False, indent=2)
            summary["succeeded"].append(
                {
                    "image": str(relative_path),
                    "mask": str(mask_path.relative_to(output_path)),
                    "analysis": str(analysis_path.relative_to(output_path)),
                }
            )
            print(f"Completed: {relative_path}")
        except Exception as error:
            summary["failed"].append({"image": str(relative_path), "error": f"{type(error).__name__}: {error}"})
            print(f"Failed: {relative_path}: {type(error).__name__}: {error}", file=sys.stderr)
    cv2_module.imwrite = original_imwrite

    output_path.mkdir(parents=True, exist_ok=True)
    summary_path = output_path / "summary.json"
    with summary_path.open("w", encoding="utf-8") as handle:
        json.dump(summary, handle, ensure_ascii=False, indent=2)
    print(f"Summary: {summary_path}")
    print(f"Completed {len(summary['succeeded'])}/{len(image_paths)} images.")
    return 0 if not summary["failed"] else 1


if __name__ == "__main__":
    try:
        raise SystemExit(run())
    except Exception as error:
        print(f"Pipeline stopped: {type(error).__name__}: {error}", file=sys.stderr)
        raise SystemExit(2)
