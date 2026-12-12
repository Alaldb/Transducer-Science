"""Figure 4: recorded free decay (top) and the peaks used in the fit (bottom)."""
import matplotlib.pyplot as plt
from style import W, MUTED, BLUE, ORANGE, save
from damping import T_RELEASE, A_MIN, load

t, y, y_eq, tp, A = load()
print(f"y_eq = {y_eq:.3f} cm, {len(A)} peaks used")

fig, ax = plt.subplots(figsize=(W, 2.1))
ax.plot(t, y, color=BLUE, lw=0.7)
ax.axhline(y_eq, color=ORANGE, ls="--", lw=0.8)
ax.axvspan(0, T_RELEASE, color=MUTED, alpha=0.15)
ax.set_xlabel("t [s]")
ax.set_ylabel("y [cm]")
save(fig, "damping_trace")

fig, ax = plt.subplots(figsize=(W, 2.1))
m = t > T_RELEASE
ax.plot(t[m], y[m], color=BLUE, lw=0.7)
ax.plot(tp, A + y_eq, "o", ms=2.5, color=ORANGE, label=f"Peaks used (A > {A_MIN} cm)")
ax.axhline(y_eq, color=ORANGE, ls="--", lw=0.8)
ax.set_xlabel("t [s]")
ax.set_ylabel("y [cm]")
ax.legend()
save(fig, "damping_peaks")
