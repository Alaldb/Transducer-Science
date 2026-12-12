# Code of Figs. 4 and 5

Language: Python 3 (tested with Python 3.13, numpy, scipy, matplotlib).

    pip install numpy scipy matplotlib

Run each script from this folder:

    python fig4_damping_peaks.py   # Fig. 4
    python fig5_damping_decay.py   # Fig. 5 and Table III

Each script prints its numbers and writes `output/<name>.pdf` and `.png`.

## Data files (folder `data/`)

| File | Content | Used by |
|---|---|---|
| `ringdown_damping.csv` | Kinovea export of a free decay without current (vertical position, cm) | fig4, fig5 |

| File | Purpose |
|---|---|
| `style.py` | common plot style and `save()` |
| `damping.py` | reads the decay and picks the peaks |
