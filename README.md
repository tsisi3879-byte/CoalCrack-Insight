# CoalCrack-Insight

CoalCrack-Insight identifies cracks in coal images with SegFormer-RDA and passes binary masks to DigitalRock for topology and crack parameter analysis. The repository includes segmentation code, six model checkpoints, image and label pairs, archived evaluation results, and a reproducible example.

## Installation

Use Python 3.10 in a fresh virtual environment. The CPU example was tested on Windows with Python 3.10.5 and PyTorch 2.7.1. No GPU or DigitalRock installation is required for the segmentation test. The project files occupy approximately 1.14 GB with the weights, excluding Git history and the Python environment.

Install Git and [Git LFS](https://git-lfs.com/) before cloning. Run these commands in a terminal.

```sh
git lfs install
git clone https://github.com/tsisi3879-byte/CoalCrack-Insight.git
cd CoalCrack-Insight
git lfs pull
python -m pip install -r requirements.txt
```

If the checkpoint is only a few hundred bytes, run `git lfs pull` to retrieve the model data. For CUDA, use a matching [PyTorch build](https://pytorch.org/get-started/locally/). Large raster prediction also requires GDAL with Python bindings. ONNX export requires ONNX and optionally onnxsim.

## Quick test

From the repository root, run the following command.

```sh
python quick_test.py
```

The script loads `logs_improve/best_epoch_weights.pth` on the CPU, segments `examples/input.tif`, and writes `result/quick_test/mask.tif`. Open this grayscale TIFF to inspect black cracks (0) on a white background (255).

A successful reference run prints `PASS: segmentation (crack IoU = 1.000000)`. The test exits with a nonzero status if the mask dimensions or pixel values are invalid or if crack intersection over union (IoU) falls below 0.99.

| Example file | Description |
| --- | --- |
| [input.tif](examples/input.tif) | A 512 x 512 crop of `liefeng/VOC2007/JPEGImages/1(2).tif` starting at pixel (630, 630), measured from the top left |
| [mask.tif](examples/mask.tif) | Reference prediction with 21,892 crack pixels and 240,252 background pixels |
| [expected_results.json](examples/expected_results.json) | Image dimensions, pixel counts and seven reference topology values |

The reference mask was generated with the bundled B2 checkpoint. Agreement measures reproducibility of the prediction. It does not measure accuracy against manual annotations.

## DigitalRock module installation

The DigitalRock source and its three direct helper modules are included in `digitalrock/`. Install the pinned module dependencies from the repository root:

```bash
python -m pip install -r requirements.txt -r requirements-digitalrock.txt
```

The module targets Python 3.10. Tkinter is included in most Windows Python installations. On Debian or Ubuntu, install `python3-tk` if it is missing. `open3d` is a large dependency and may take time to install. Source text uses Unicode escape sequences for localized comments and diagnostic labels, preserving runtime strings while keeping repository files ASCII-only. The module may write a license file in the user home directory on import.

Run the full CPU test with DigitalRock:

```bash
python quick_test.py --digitalrock-path digitalrock
```

This runs the full pipeline on the bundled example image. It checks the segmentation mask and compares the seven values in `topological_paras_dict` with the reference JSON. A successful run also prints `PASS: DigitalRock topology`. The full report is saved to `result/quick_test/analysis/input.tif.json`. Different dependency versions or small changes in the mask can change the topology.

## Analyze your own images

```sh
python run_crack_analysis.py --input examples/input.tif --output result/crack_parameter_analysis --weights logs_improve/best_epoch_weights.pth --phi b2 --device cpu --digitalrock-path digitalrock --min-len 2
```

Replace the input with a file or directory. Use `--recursive` for nested folders and `--device auto` to use CUDA when available. Run `python run_crack_analysis.py --help` for all options.

The pipeline converts each class mask to a grayscale TIFF, loads the pixel array, and calls DigitalRock's `get_cracks_infos_for_imagei` and `get_cracks_vectors_statistical_dict`. The adapter enables the image results branch required by the local DigitalRock implementation and closes figures during batch processing. Use `--show-image-results` or `--show-statistics` to save diagnostic plots.

- `masks/` contains binary TIFF images.
- `analysis/` contains per-image JSON reports with crack records, nodes, topology, branch types, statistics and vectors. DigitalRock intermediate files are isolated by image.
- `summary.json` lists successful and failed inputs.

## Repository contents and training data

| Path | Purpose |
| --- | --- |
| `nets/`, `utils/` | Network architecture, losses, data loading and evaluation utilities |
| `model_data/`, `logs_improve/` | B0, B1 and B2 pretrained weights, training checkpoints and logs |
| `train.py`, `train_improve.py` | Training entry points |
| `predict.py`, `predictbig.py` | Standard and large raster inference |
| `get_miou.py`, `result/` | Evaluation script and archived results |
| `digitalrock/` | DigitalRock calculation module and its helper source files |
| `requirements-digitalrock.txt` | Pinned dependencies for DigitalRock |
| `liefeng/VOC2007/` | 54 input images and 54 corresponding labels |

The two classes are background and crack (called `feng` in historical results). The original split lists, `train.txt` and `val.txt`, are missing from `liefeng/VOC2007/ImageSets/Segmentation/`. The original training and validation counts of 1,147 and 203 cannot be reconstructed from the included pairs alone. To reproduce training, supply the original data and split lists and run `python prepare_dataset_splits.py` to check the lists. Neither quick test uses these splits.

## Licensing

This repository does not currently specify an open-source license. Check the applicable permissions before reusing or redistributing the code, weights or data. DigitalRock source files were provided by the author and are included here. No open-source license has been specified for this repository.
