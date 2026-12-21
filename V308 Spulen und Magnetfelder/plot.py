from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

header = (Path(__file__).resolve().parent / "header-matplotlib.tex").as_posix()
plt.rcParams["pgf.preamble"] = rf"\input{{{header}}}"

sigma_x_cm = 0.05
sigma_B1_mT = 0.0005   # Tab 1 & 2
sigma_B2_mT = 0.005    # Tab 3 & 4

# Lange Spule
x1_cm = np.array([
    1.4, 1.8, 2.1, 2.4, 2.6, 2.8, 3.1, 3.3, 3.5, 3.7, 4.0, 4.2, 4.4, 4.8, 5.2,
    8.4, 8.9, 9.4, 9.9, 10.4, 10.9, 11.4, 11.9, 12.4, 12.9
])
mT1 = np.array([
    3.213, 3.195, 3.178, 3.165, 3.153, 3.137, 3.118, 3.103, 3.083, 3.070,
    3.035, 2.992, 2.947, 2.873, 2.760, 0.682, 0.467, 0.353, 0.265, 0.215,
    0.176, 0.143, 0.118, 0.102, 0.087
])

# Quad Fit
mask_fit = x1_cm <= 3.5
coeffs, cov = np.polyfit(x1_cm[mask_fit] ** 2, mT1[mask_fit], 1, cov=True)
c_fit = -coeffs[0]
B0_fit = coeffs[1]
sigma_c = np.sqrt(cov[0, 0])
sigma_B0 = np.sqrt(cov[1, 1])

x_fit_region = np.linspace(1.4, 3.5, 100)
x_extrap = np.linspace(0.0, 1.4, 50)

fig1, ax1 = plt.subplots(figsize=(7, 4.5))
ax1.errorbar(
    x1_cm, mT1,
    xerr=sigma_x_cm,
    yerr=sigma_B1_mT,
    fmt="x", color="red", ecolor="darkred", elinewidth=1.0, capsize=2.5,
    zorder=3,
    label=r"Messwerte ($\sigma_x = 0{,}05\,\mathrm{cm}$, $\sigma_B = 0{,}0005\,\mathrm{mT}$)"
)
ax1.plot(
    x_fit_region, B0_fit - c_fit * x_fit_region**2, "-",
    color="tab:blue", linewidth=1.5,
    label=r"Quadratischer Fit ($1{,}4\text{--}3{,}5\,\mathrm{cm}$)"
)
ax1.plot(
    x_extrap, B0_fit - c_fit * x_extrap**2, "--",
    color="tab:blue", linewidth=1.2,
    label=rf"Extrapolation: $B_0 = ({B0_fit:.2f} \pm {sigma_B0:.2f})\,\mathrm{{mT}}$".replace(".", ",")
)
ax1.axvline(7.9, color="gray", linestyle=":", linewidth=1.2, label=r"Spulenende ($7{,}9\,\mathrm{cm}$)")
ax1.set_xlabel(r"$x / \mathrm{cm}$")
ax1.set_ylabel(r"$B / \mathrm{mT}$")
ax1.grid(True, linestyle="--", alpha=0.5)
ax1.legend()
fig1.savefig("build/v308l_spule.pdf", bbox_inches="tight")

# Kurze Spule
x2_cm = np.array([
    -2.0, -1.5, -1.0, -0.5, 0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5,
    5.0, 5.5, 6.0, 6.5, 7.0, 7.5, 8.0
])
mT2 = np.array([
    11.04, 11.33, 11.58, 11.67, 11.66, 11.56, 11.30, 10.92, 10.52, 9.31, 7.87,
    7.20, 6.52, 5.62, 4.89, 4.24, 3.74, 3.31, 2.96, 2.56, 2.34
])

fig2, ax2 = plt.subplots(figsize=(7, 4.5))
ax2.errorbar(
    x2_cm, mT2,
    xerr=sigma_x_cm,
    yerr=sigma_B2_mT,
    fmt="x", color="red", ecolor="darkred", elinewidth=1.0, capsize=2.5,
    zorder=3,
    label=r"Messwerte ($\sigma_x = 0{,}05\,\mathrm{cm}$, $\sigma_B = 0{,}005\,\mathrm{mT}$)"
)
ax2.axvline(4.5, color="gray", linestyle=":", linewidth=1.2, label=r"Spulenende ($4{,}5\,\mathrm{cm}$)")
ax2.set_xlabel(r"$x / \mathrm{cm}$")
ax2.set_ylabel(r"$B / \mathrm{mT}$")
ax2.grid(True, linestyle="--", alpha=0.5)
ax2.legend()
fig2.savefig("build/v308k_spule.pdf", bbox_inches="tight")



sigma_BH_mT = 0.0005

# Helmholtz 1. Stellung
xH1_cm = np.array([
    0.7, 0.9, 1.2, 1.4, 1.5, 1.7, 1.9, 2.1, 2.3, 2.6,
    7.9, 8.3, 8.7, 9.1, 9.5, 9.9, 10.3, 10.7, 11.1, 11.5
])
mTH1 = np.array([
    3.067, 4.085, 4.250, 4.257, 4.350, 4.256, 4.277, 4.257, 4.250, 4.190,
    3.286, 3.007, 2.793, 2.577, 2.379, 2.184, 2.017, 1.856, 1.700, 1.556
])

fig3, ax3 = plt.subplots(figsize=(7, 4.5))
ax3.errorbar(
    xH1_cm, mTH1,
    xerr=sigma_x_cm, yerr=sigma_BH_mT,
    fmt="x", color="red", ecolor="darkred", elinewidth=1.0, capsize=2.5,
    zorder=3,
    label=r"Messwerte ($\sigma_x = 0{,}05\,\mathrm{cm}$, $\sigma_B = 0{,}0005\,\mathrm{mT}$)"
)
ax3.set_xlabel(r"$x / \mathrm{cm}$")
ax3.set_ylabel(r"$B / \mathrm{mT}$")
ax3.grid(True, linestyle="--", alpha=0.5)
ax3.legend()
fig3.savefig("build/v308HH_1.pdf", bbox_inches="tight")

# Helmholtz 2. Stellung
xH2_cm = np.array([
    0.8, 1.0, 1.2, 1.4, 1.6, 2.0, 2.4, 2.6, 2.8, 3.0,
    8.4, 8.8, 9.2, 9.6, 10.0, 10.4, 10.8, 11.2, 11.6, 12.0
])
mTH2 = np.array([
    4.799, 4.900, 4.836, 4.883, 4.834, 4.833, 4.844, 4.921, 4.860, 4.942,
    3.728, 3.487, 3.253, 2.955, 2.784, 2.565, 2.359, 2.170, 1.987, 1.813
])

fig4, ax4 = plt.subplots(figsize=(7, 4.5))
ax4.errorbar(
    xH2_cm, mTH2,
    xerr=sigma_x_cm, yerr=sigma_BH_mT,
    fmt="x", color="red", ecolor="darkred", elinewidth=1.0, capsize=2.5,
    zorder=3,
    label=r"Messwerte ($\sigma_x = 0{,}05\,\mathrm{cm}$, $\sigma_B = 0{,}0005\,\mathrm{mT}$)"
)
ax4.set_xlabel(r"$x / \mathrm{cm}$")
ax4.set_ylabel(r"$B / \mathrm{mT}$")
ax4.grid(True, linestyle="--", alpha=0.5)
ax4.legend()
fig4.savefig("build/v308HH_2.pdf", bbox_inches="tight")

# Helmholtz 3. Stellung
xH3_cm = np.array([
    0.8, 1.2, 1.6, 2.0, 2.4, 2.8, 3.2, 3.6, 4.0, 4.4,
    10.5, 11.0, 11.5, 12.0, 12.5, 13.0, 13.5, 14.0, 14.5, 15.0
])
mTH3 = np.array([
    4.275, 4.210, 4.142, 4.104, 4.081, 4.078, 4.091, 4.124, 4.171, 4.228,
    3.582, 3.333, 3.069, 2.785, 2.541, 2.278, 2.047, 1.827, 1.640, 1.446
])

fig5, ax5 = plt.subplots(figsize=(7, 4.5))
ax5.errorbar(
    xH3_cm, mTH3,
    xerr=sigma_x_cm, yerr=sigma_BH_mT,
    fmt="x", color="red", ecolor="darkred", elinewidth=1.0, capsize=2.5,
    zorder=3,
    label=r"Messwerte ($\sigma_x = 0{,}05\,\mathrm{cm}$, $\sigma_B = 0{,}0005\,\mathrm{mT}$)"
)
ax5.set_xlabel(r"$x / \mathrm{cm}$")
ax5.set_ylabel(r"$B / \mathrm{mT}$")
ax5.grid(True, linestyle="--", alpha=0.5)
ax5.legend()
fig5.savefig("build/v308HH_3.pdf", bbox_inches="tight")

# Solenoid
I_S = np.array([0.0, 0.8, 1.6, 2.4, 3.2, 4.0, 4.8, 5.6, 6.4, 7.2, 8.0, 7.0, 6.0, 5.0, 4.0, 3.0, 2.0, 1.0, 0.0, -0.2, -0.4, -0.41, -0.6, -0.8, -1.0, -2.0, -3.0, -4.0, -5.0, -6.0, -7.0, -8.0, -7.0, -6.0, -5.0, -4.0, -3.0, -2.0, -1.0, 0.0, 0.2, 0.4, 0.42, 0.6, 0.8, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0])
mTS = np.array([0.0, 79.7, 219.0, 335.4, 420.5, 483.6, 532.6, 571.6, 605.9, 634.1, 674.8, 657.8, 637.8, 614.2, 582.5, 541.1, 481.4, 358.7, 136.4, 63.5, 26.5, 0.0, -11.5, -50.7, -91.1, -270.0, -406.7, -494.7, -557.2, -603.7, -642.9, -676.9, -657.6, -636.5, -609.7, -576.3, -531.0, -471.3, -349.4, -129.7, -70.6, -14.7, 0.0, 16.7, 54.2, 100.2, 297.3, 428.1, 504.9, 562.9, 609.2, 640.7, 674.2])

fig6, ax6 = plt.subplots(figsize=(7, 4.5))
ax6.plot(I_S, mTS, "x", color="red", label="Messwerte")
ax6.set_xlabel("I/A")
ax6.set_ylabel("B/mT")
ax6.grid(True, linestyle="--", alpha=0.5)
ax6.legend()
fig6.savefig("build/v308S.pdf")