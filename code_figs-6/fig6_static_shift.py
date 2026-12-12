"""Figure 6 and the force-per-ampere table: static test with 1 A in one coil."""
import matplotlib.pyplot as plt
from style import W, INK, BLUE, ORANGE, save
from static_shift import K, DK, analyse

for coil, name in (("left", "static_shift"), ("right", "static_shift_right")):
    t, x, segments, means, dx, fprime = analyse(coil)
    print(f"{coil:5s} coil: dx = {1000 * dx:.3f} mm, |f'| = {fprime:.4f} +- {fprime * DK / K:.4f} N/A")

    fig, ax = plt.subplots(figsize=(W, 2.4))
    ax.plot(t, x, color=BLUE, lw=0.6)
    for i, ((a, b), mean, c) in enumerate(zip(segments, means, (INK, ORANGE)), 1):
        ax.axvspan(t[a], t[b], color=c, alpha=0.08)
        ax.axhline(mean, color=c, ls="--", lw=0.9, label=f"Mean {i} = {mean:.4f} cm")
    ax.set_xlabel("Time [ms]")
    ax.set_ylabel("Horizontal position [cm]")
    ax.legend()
    save(fig, name)
