# Code of Fig. 6

Language: Python 3 (tested with Python 3.13, numpy, pandas, matplotlib).

    pip install numpy pandas matplotlib

Run each script from this folder:

    python fig6_static_shift.py   # Fig. 6 and the force per ampere of both coils
    python gaussian_profile.py    # illustrative Gaussian profile of f'

Each script prints its numbers and writes `output/<name>.pdf` and `.png`.
`fcalculation.m` is the MATLAB version of the same analysis (R2023b or newer).

## Data files (folder `data/`)

| File | Content | Used by |
|---|---|---|
| `static_shift_left_coil.csv` | Kinovea export, 1 A switched on and off in the left coil | fig6, gaussian_profile |
| `static_shift_right_coil.csv` | The same for the right coil | fig6, gaussian_profile |

| File | Purpose |
|---|---|
| `style.py` | common plot style and `save()` |
| `static_shift.py` | finds the rest intervals and computes the force per ampere |
