"""Free decay without current: reading and peak picking, shared by Figs. 4 and 5."""
import numpy as np
from scipy.signal import find_peaks

PATH = "data/ringdown_damping.csv"
T_RELEASE = 3.6   # s, earlier samples are the pull and the hand hold
T_REST = 13.0     # s, the slider is at rest after this time
A_MIN = 0.03      # cm, smaller peaks are noise
M_EFF = 0.1145    # kg


def load():
    """Return t [s], y [cm], the rest position and the time and amplitude of each peak."""
    t, y = [], []
    with open(PATH, encoding="utf-8-sig") as fh:
        next(fh)
        for line in fh:
            a, b = line.strip().replace('"', "").split(";")
            t.append(float(a.replace(",", ".")) / 1000.0)
            y.append(float(b.replace(",", ".")))
    t, y = np.array(t), np.array(y)
    y_eq = y[t > T_REST].mean()
    idx, _ = find_peaks(y, prominence=0.05)
    idx = idx[t[idx] > T_RELEASE]
    tp, A = t[idx], y[idx] - y_eq
    return t, y, y_eq, tp[A > A_MIN], A[A > A_MIN]
