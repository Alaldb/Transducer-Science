"""Illustrative Gaussian profile of f'. Only the value at x = 0 is measured."""
import numpy as np
import matplotlib.pyplot as plt
from style import W, BLUE, ORANGE, save
from static_shift import analyse

fig, ax = plt.subplots(figsize=(W, 2.4))
for coil, colour in (("left", BLUE), ("right", ORANGE)):
    a = analyse(coil)[-1]
    w = a * np.exp(-0.5)   # nominal width: this number read in metres, not measured
    print(f"{coil:5s} coil: a = {a:.4f} N/A, nominal w = {1000 * w:.1f} mm")
    x = np.linspace(-4 * w, 4 * w, 1000)
    ax.plot(1000 * x, a * np.exp(-x ** 2 / (2 * w ** 2)), color=colour, label=f"{coil.title()} coil")
    ax.plot(0, a, "o", color=colour, ms=4)
ax.set_xlabel("x [mm]")
ax.set_ylabel("|f'(x)| [N/A]")
ax.legend()
save(fig, "gaussian_fprime")
