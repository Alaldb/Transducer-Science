"""Effective mass and stiffness from two free decays, without and with an added mass."""
import numpy as np

F1 = 5.452      # Hz, slider alone
F2 = 4.724      # Hz, slider with the added mass
DELTA_M = 0.038  # kg

w1, w2 = 2 * np.pi * F1, 2 * np.pi * F2
m_eff = DELTA_M / ((w1 / w2) ** 2 - 1)
print(f"m_eff = {1000 * m_eff:.1f} g")
print(f"K0    = {m_eff * w1 ** 2:.1f} N/m")
