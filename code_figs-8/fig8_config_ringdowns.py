"""Figure 8: configuration test, free decays at 0, +0.4 and -0.4 A."""
import matplotlib.pyplot as plt
from style import W, INK, BLUE, save
from kinovea_peaks import RINGDOWN_CSV, RINGDOWN_SEGMENTS, load_kinovea_csv

t, x = load_kinovea_csv(RINGDOWN_CSV)   # x in mm
fig, ax = plt.subplots(figsize=(W, 2.1))
ax.plot(t, x / 10, color=BLUE, lw=0.6)
for current, (t0, t1) in RINGDOWN_SEGMENTS.items():
    ax.text(t0 + 3, 1.2, f"{current:+.1f} A" if current else "0 A", color=INK)
ax.set_xlabel("t [s]")
ax.set_ylabel("Horizontal position [cm]")
save(fig, "config_ringdowns")
