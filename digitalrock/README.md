# DigitalRock module

This directory contains the DigitalRock calculation module and the three helper modules it imports: `pyplots.py`, `pyguis.py`, and `pyfiles.py`. These source files were provided by the author for inclusion in CoalCrack-Insight.

The DigitalRock module currently targets Python 3.10. Its direct runtime imports include OpenCV, SciPy, scikit-image, Shapely, NumPy, Tkinter, Open3D, Matplotlib, ImageIO, pandas, seaborn, xlwings, and windrose. The pinned package list is in the repository-root `requirements-digitalrock.txt`.

Install the project and module dependencies from the repository root:

```bash
python -m pip install -r requirements.txt -r requirements-digitalrock.txt
```

Tkinter is included with most Windows Python installations. On Debian or Ubuntu, install the operating-system package `python3-tk` if Tkinter is unavailable.

The helper modules are bundled because the original source imports them directly. `pyfiles.py` imports xlwings at module load time, so xlwings is required even when spreadsheet features are unused. `open3d` is a large dependency and may take time to download and install.

Source comments and diagnostic labels are stored as Unicode escape sequences. Algorithmic behavior and result keys have been preserved. The `Plotter` registration decorator attempts to create or update an expiring, use-limited license file in the user home directory during import. A writable home directory is recommended. See the root README for the end-to-end quick test and batch-analysis commands.
