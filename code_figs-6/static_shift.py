"""Rest positions of the static test and the force per ampere of one coil."""
import numpy as np
import pandas as pd

K, DK = 135.5, 3.8     # N/m, stiffness from the static test (Fig. 3)
I = 1.0                # A
WINDOW = 100           # samples of the moving standard deviation
THRESHOLD = 0.003      # cm
MIN_DURATION = 3000    # ms


def analyse(coil):
    """Return t [ms], x [cm], the two rest intervals, their means, dx [m] and |f'| [N/A]."""
    d = pd.read_csv(f"data/static_shift_{coil}_coil.csv", sep=";", decimal=",").dropna()
    t, x = d.iloc[:, 0].to_numpy(float), d.iloc[:, 1].to_numpy(float)
    std = pd.Series(x).rolling(WINDOW, center=True, min_periods=2).std()
    flat = (std < THRESHOLD).to_numpy().astype(int)
    edges = np.diff(np.r_[0, flat, 0])
    starts, ends = np.where(edges == 1)[0], np.where(edges == -1)[0] - 1
    keep = t[ends] - t[starts] >= MIN_DURATION
    segments = list(zip(starts[keep], ends[keep]))[-2:]
    means = [x[a:b + 1].mean() for a, b in segments]
    dx = abs(means[1] - means[0]) / 100   # cm -> m
    return t, x, segments, means, dx, K * dx / I
