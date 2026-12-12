# Code of Fig. 3

Language: Python 3 (tested with Python 3.13, numpy, matplotlib).

    pip install numpy matplotlib

Run each script from this folder:

    python fig3_static_test.py   # Fig. 3 and the static stiffness
    python effective_mass.py     # effective mass and stiffness from the added-mass test

Each figure script prints its numbers and writes `output/<name>.pdf` and `.png`.

## Data files (folder `data/`)

| File | Content | Used by |
|---|---|---|
| `static_test.csv` | Dynamometer force and displacement for each photograph of the static test | fig3 |

The values of `static_test.csv` were digitised from the plot of the original analysis, so the
uncertainty of the fit can differ slightly from the one in the report.

`effective_mass.py` contains its two frequencies; the recordings of the added-mass test are not included.
