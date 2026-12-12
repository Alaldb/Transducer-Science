"""Figure 5 and Table III: exponential fits of the peak amplitudes."""
import numpy as np
import matplotlib.pyplot as plt
from style import W, INK, MUTED, BLUE, ORANGE, save
from damping import M_EFF, load

_, _, _, tp, A = load()


def fit(tp_, A_, name):
    slope, intercept = np.polyfit(tp_, np.log(A_), 1)
    s = -slope
    wd = 2 * np.pi / np.mean(np.diff(tp_))
    zeta = s / np.hypot(s, wd)
    print(f"{name:12s}: f_d = {wd / (2 * np.pi):.3f} Hz  s = {s:.3f} 1/s  "
          f"zeta = {zeta:.4f}  c = {2 * M_EFF * s:.3f} N s/m")
    return tp_, np.exp(intercept - s * tp_), zeta


fits = [(fit(tp, A, "all peaks"), MUTED, "All"),
        (fit(tp[:15], A[:15], "large peaks"), ORANGE, "Large"),
        (fit(tp[-15:], A[-15:], "small peaks"), BLUE, "Small")]

fig, ax = plt.subplots(figsize=(W, 2.3))
ax.semilogy(tp, A, "o", ms=2.5, color=INK)
for (tt, curve, zeta), colour, name in fits:
    ax.semilogy(tt, curve, color=colour, label=rf"{name} peaks: $\zeta$ = {zeta:.4f}")
ax.set_xlabel("t [s]")
ax.set_ylabel("Peak amplitude [cm]")
ax.legend()
save(fig, "damping_decay")
