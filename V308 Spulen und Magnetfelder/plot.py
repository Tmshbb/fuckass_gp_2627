from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

# Lange Spule
x1 = np.array([0.014, 0.018, 0.021, 0.024, 0.026, 0.028, 0.031, 0.033, 0.035, 0.037, 0.040, 0.042, 0.044, 0.048, 0.052, 0.084, 0.089, 0.094, 0.099, 0.104, 0.109, 0.114, 0.119, 0.124, 0.129])
mT1 = np.array([3.213, 3.195, 3.178, 3.165, 3.153, 3.137, 3.118, 3.103, 3.083, 3.070, 3.035, 2.992, 2.947, 2.873, 2.760, 0.682, 0.467, 0.353, 0.265, 0.215, 0.176, 0.143, 0.118, 0.102, 0.087])

fig1, ax1 = plt.subplots(figsize=(7, 4.5))
ax1.plot(x1, mT1, "x", color="red", label="Messwerte")
ax1.set_xlabel("x/m")
ax1.set_ylabel("B/mT")
ax1.grid(True, linestyle="--", alpha=0.5)
ax1.legend()

out_dir = Path(__file__).parent / "build"
out_dir.mkdir(exist_ok=True)
fig1.savefig(out_dir / "v308l_spule.pdf")

# Kurze Spule
x2 = np.array([-0.020, -0.015, -0.010, -0.005, 0.000, 0.005, 0.010, 0.015, 0.020, 0.025, 0.030, 0.035,  0.040,  0.045,  0.050, 0.055, 0.060, 0.065, 0.070, 0.075, 0.080])
mT2 = np.array([11.04, 11.33, 11.58, 11.67, 11.66, 11.56, 11.30, 10.92, 10.52, 9.31, 7.87, 7.20, 6.52, 5.62, 4.89, 4.24, 3.74, 3.31, 2.96, 2.56, 2.34])

fig2, ax2 = plt.subplots(figsize=(7, 4.5))
ax2.plot(x2, mT2, "x", color="red", label="Messwerte")
ax2.set_xlabel("x/m")
ax2.set_ylabel("B/mT")
ax2.grid(True, linestyle="--", alpha=0.5)
ax2.legend()

fig2.savefig(out_dir / "v308k_spule.pdf")

# Helmholtz 1. Stellung
xH1 = np.array([0.7, 0.9, 1.2, 1.4, 1.7, 1.9, 2.1, 2.3, 2.6, 1.5, 7.9, 8.3, 8.7, 9.1, 9.5, 9.9, 10.3, 10.7, 11.1, 11.5]) / 100
mTH1 = np.array([3.067, 4.085, 4.250, 4.257, 4.256, 4.277, 4.257, 4.250, 4.190, 4.35, 3.286,  3.007, 2.793, 2.577, 2.379, 2.184, 2.017, 1.856, 1.700, 1.556])

fig3, ax3 = plt.subplots(figsize=(7, 4.5))
ax3.plot(xH1, mTH1, "x", color="red", label="Messwerte")
ax3.set_xlabel("x/m")
ax3.set_ylabel("B/mT")
ax3.grid(True, linestyle="--", alpha=0.5)
ax3.legend()

fig3.savefig(out_dir / "v308HH_1.pdf")

# Helmholtz 2. Stellung
xH2 = np.array([0.8, 1.2, 1.6, 2.0, 2.4, 2.8, 1.0, 1.4, 2.6, 3.0, 8.4, 8.8, 9.2, 9.6, 10.0, 10.4, 10.8, 11.2, 11.6, 12.0]) / 100
mTH2 = np.array([4.799, 4.836, 4.834, 4.833, 4.844, 4.860, 4.900, 4.883, 4.921, 4.942, 3.728, 3.487, 3.253, 2.955, 2.784, 2.565, 2.359, 2.170, 1.987, 1.813])

fig4, ax4 = plt.subplots(figsize=(7, 4.5))
ax4.plot(xH2, mTH2, "x", color="red", label="Messwerte")
ax4.set_xlabel("x/m")
ax4.set_ylabel("B/mT")
ax4.grid(True, linestyle="--", alpha=0.5)
ax4.legend()

fig4.savefig(out_dir / "v308HH_2.pdf")

# Helmholtz 3. Stellung
xH3 = np.array([0.8, 1.2, 1.6, 2.0, 2.4, 2.8, 3.2, 3.6, 4.0, 4.4, 10.5, 11.0, 11.5, 12.0, 12.5, 13.0, 13.5, 14.0, 14.5, 15.0]) / 100
mTH3 = np.array([4.275, 4.210, 4.142, 4.104, 4.081, 4.078, 4.091, 4.124, 4.171, 4.228, 3.582, 3.333, 3.069, 2.785, 2.541, 2.278, 2.047, 1.827, 1.640, 1.446])

fig5, ax5 = plt.subplots(figsize=(7, 4.5))
ax5.plot(xH3, mTH3, "x", color="red", label="Messwerte")
ax5.set_xlabel("x/m")
ax5.set_ylabel("B/mT")
ax5.grid(True, linestyle="--", alpha=0.5)
ax5.legend()

fig5.savefig(out_dir / "v308HH_3.pdf")

# Solioid
I_S = np.array([0.0, 0.8, 1.6, 2.4, 3.2, 4.0, 4.8, 5.6, 6.4, 7.2, 8.0, 7.0, 6.0, 5.0, 4.0, 3.0, 2.0, 1.0, 0.0, -0.2, -0.4, -0.41, -0.6, -0.8, -1.0, -2.0, -3.0, -4.0, -5.0, -6.0, -7.0, -8.0, -7.0, -6.0, -5.0, -4.0, -3.0, -2.0, -1.0, 0.0, 0.2, 0.4, 0.42, 0.6, 0.8, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0])
mTS = np.array([0.0, 79.7, 219.0, 335.4, 420.5, 483.6, 532.6, 571.6, 605.9, 634.1, 674.8, 657.8, 637.8, 614.2, 582.5, 541.1, 481.4, 358.7, 136.4, 63.5, 26.5, 0.0, -11.5, -50.7, -91.1, -270.0, -406.7, -494.7, -557.2, -603.7, -642.9, -676.9, -657.6, -636.5, -609.7, -576.3, -531.0, -471.3, -349.4, -129.7, -70.6, -14.7, 0.0, 16.7, 54.2, 100.2, 297.3, 428.1, 504.9, 562.9, 609.2, 640.7, 674.2])

fig6, ax6 = plt.subplots(figsize=(7, 4.5))
ax6.plot(I_S, mTS, "x", color="red", label="Messwerte")
ax6.set_xlabel("I/A")
ax6.set_ylabel("B/mT")
ax6.grid(True, linestyle="--", alpha=0.5)
ax6.legend()

fig6.savefig(out_dir / "v308S.pdf")