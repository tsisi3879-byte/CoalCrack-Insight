"""Run the bundled CPU regression test, optionally checking DigitalRock topology."""

import argparse
import json
import math
from pathlib import Path
import subprocess
import sys

import numpy as np
from PIL import Image

from run_crack_analysis import write_binary_mask
from segformer import SegFormer_Segmentation

ROOT = Path(__file__).resolve().parent
EXAMPLES = ROOT / "examples"
OUTPUT = ROOT / "result" / "quick_test"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--digitalrock-path", type=Path, help="Also test the external DigitalRock module.")
    args = parser.parse_args()
    weights = ROOT / "logs_improve" / "best_epoch_weights.pth"
    if not weights.is_file() or weights.stat().st_size < 1024:
        raise SystemExit("Missing checkpoint. Install Git LFS and run git lfs pull.")
    expected = json.loads((EXAMPLES / "expected_results.json").read_text())
    source = EXAMPLES / "input.tif"
    if args.digitalrock_path:
        subprocess.run([
            sys.executable, str(ROOT / "run_crack_analysis.py"),
            "--input", str(source), "--output", str(OUTPUT), "--device", "cpu",
            "--digitalrock-path", str(args.digitalrock_path.resolve()),
        ], check=True)
        path = OUTPUT / "masks" / "input.tif_mask.tif"
    else:
        model = SegFormer_Segmentation(model_path=str(weights), cuda=False, phi="b2", num_classes=2)
        path = OUTPUT / "mask.tif"
        with Image.open(source) as image:
            write_binary_mask(model.predict_mask(image), path)

    with Image.open(path) as image, Image.open(EXAMPLES / "mask.tif") as reference:
        if image.mode != "L" or image.size != (expected["width"], expected["height"]) or image.size != reference.size:
            raise SystemExit("Unexpected mask format or dimensions.")
        actual = np.asarray(image)
        target = np.asarray(reference)
    if np.unique(actual).tolist() != [0, 255]:
        raise SystemExit("Expected black cracks and a white background.")
    if np.count_nonzero(target == 0) != expected["crack_pixels"] or np.count_nonzero(target == 255) != expected["background_pixels"]:
        raise SystemExit("Reference mask and expected pixel counts disagree.")
    iou = np.count_nonzero((actual == 0) & (target == 0)) / np.count_nonzero((actual == 0) | (target == 0))
    if iou < 0.99:
        raise SystemExit(f"Crack IoU {iou:.6f} is below 0.99.")
    print(f"PASS: segmentation (crack IoU = {iou:.6f})")
    if args.digitalrock_path:
        report = json.loads((OUTPUT / "analysis" / "input.tif.json").read_text(encoding="utf-8"))
        for key, value in expected["topological_paras_dict"].items():
            observed = report["topological_paras_dict"][key]
            if not math.isclose(observed, value, rel_tol=1e-6, abs_tol=1e-8):
                raise SystemExit(f"Unexpected {key}: expected {value}, got {observed}")
        print("PASS: DigitalRock topology")


if __name__ == "__main__":
    main()
