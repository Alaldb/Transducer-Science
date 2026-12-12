"""Figure 3: static test, force against displacement, and the stiffness K."""
import csv
import numpy as np
import matplotlib.pyplot as plt
from style import W, INK, ORANGE, save

with open("data/static_test.csv", newline="") as fh:
    rows = list(csv.DictReader(fh))
x = np.array([float(r["displacement_mm"]) for r in rows])
F = np.array([float(r["force_N"]) for r in rows])
loading = np.array([r["direction"] == "loading" for r in rows])

(K, F0), cov = np.polyfit(x / 1000, F, 1, cov=True)
print(f"K = {K:.1f} +- {np.sqrt(cov[0, 0]):.1f} N/m, F0 = {F0:.3f} N")

fig, ax = plt.subplots(figsize=(W, 2.4))
ax.plot(x[loading], F[loading], "o", ms=4, color=INK, label="Loading")
ax.plot(x[~loading], F[~loading], "s", ms=4, color=ORANGE, label="Unloading")
xx = np.array([0.0, 24.0])
ax.plot(xx, K * xx / 1000 + F0, "--", color=INK, label=f"Linear fit: K = {K:.1f} N/m")
ax.set_xlabel("Displacement from the rest position [mm]")
ax.set_ylabel("Force [N]")
ax.legend()
save(fig, "static_test")
