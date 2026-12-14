from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import curve_fit

header = (Path(__file__).resolve().parent / "header-matplotlib.tex").as_posix()
plt.rcParams["pgf.preamble"] = rf"\input{{{header}}}"

# 1. 4a)
t1_us = np.array([0.0, 0.4, 0.8, 1.2, 1.6, 2.0, 2.4, 2.8, 3.2, 3.6, 4.0, 4.4, 4.8, 5.2, 5.6, 6.0]) * 50  # Mikrosekunden
U1_RC = (np.array([4.50, 3.80, 3.20, 2.70, 2.25, 1.90, 1.60, 1.30, 1.10, 0.80, 0.70, 0.60, 0.50, 0.30, 0.20, 0.01]) + 1.1) * 2  # V[cite: 8]

# Ablesefehler
sigma_t = 0.1 * 50e-6  # s
sigma_U = 0.1 * 2.0    # V

t_s = t1_us * 1e-6
y = np.log(U1_RC)

def linear_model(t, m, b):
    return m * t + b

m0 = (y[-1] - y[0]) / (t_s[-1] - t_s[0])
b0 = y[0] - m0 * t_s[0]

sigma_y = np.sqrt((sigma_U / U1_RC)**2 + (m0 * sigma_t)**2)

popt, pcov = curve_fit(
    linear_model,
    t_s,
    y,
    p0=[m0, b0],
    sigma=sigma_y,
    absolute_sigma=True,
)
m, b = popt
sigma_m = np.sqrt(pcov[0, 0])

tau1 = -1.0 / m
u_tau1 = sigma_m / (m**2)
print(f"tau1 = ({tau1 * 1e6:.1f} +/- {u_tau1 * 1e6:.1f}) µs")

end = 15.0 # Rand
x_min = t1_us.min() - end
x_max = t1_us.max() + end

# Ausgleichsgerade
t_fit_us = np.linspace(x_min, x_max, 200)
U_fit = np.exp(linear_model(t_fit_us * 1e-6, m, b))

fig1, ax1 = plt.subplots()
ax1.scatter(t1_us, U1_RC, label=r"Messwerte $U_C(t)$")
ax1.plot(t_fit_us, U_fit, color="tab:red", label=rf"Ausgleichsgerade ($\tau_1 = ({tau1 * 1e6:.1f} \pm {u_tau1 * 1e6:.1f})\,\unit{{\micro\second}}$)",)

ax1.set_xlim(x_min, x_max)
ax1.set_yscale("log")
ax1.set_xlabel(r"$t$ / $\unit{\micro\second}$")
ax1.set_ylabel(r"$U_C$ / $\unit{\volt}$")
ax1.grid(True, which="both", linestyle=":", linewidth=0.6)
ax1.legend()

fig1.savefig("build/v353_entladekurve")

# 2. 4b)
nu_b = np.array([99.5, 140.0, 200.0, 300.0, 430.0, 615.0, 885.0, 1275.0, 1830.0, 2635.0, 3790.0, 5450.0, 7850.0, 11290.0, 16240.0, 23360.0, 33600.0, 48330.0, 69500.0, 100000.0])
A_b = np.array([5.00, 5.00, 4.90, 4.90, 4.80, 4.20, 3.80, 3.30, 2.60, 2.00, 1.50, 1.00, 0.725, 1.00, 0.64, 0.48, 0.34, 0.23, 0.16, 0.115])
U0_b = np.full_like(A_b, 5.0)
amp_ratio = A_b / U0_b

def amp_model(nu, tau):
    return 1.0 / np.sqrt(1.0 + (2.0 * np.pi * nu * tau) ** 2)

# Startwert tau0 ~ 200 µs
popt_b, pcov_b = curve_fit(amp_model, nu_b, amp_ratio, p0=[2e-4])
tau_b = popt_b[0]
u_tau_b = np.sqrt(pcov_b[0, 0])
print(f"tau_b = ({tau_b * 1e6:.2f} +/- {u_tau_b * 1e6:.2f}) µs")

nu_b_fit = np.geomspace(nu_b.min() * 0.8, nu_b.max() * 1.2, 400)
ratio_b_fit = amp_model(nu_b_fit, tau_b)

fig2, ax2 = plt.subplots()
ax2.scatter(nu_b, amp_ratio, label=r"Messwerte $A(\nu)/U_0$")
ax2.plot(nu_b_fit, ratio_b_fit, color="tab:red", label=rf"Fit ($\tau_2 = ({tau_b * 1e6:.1f} \pm {u_tau_b * 1e6:.1f})\,\unit{{\micro\second}}$)",)

ax2.set_xscale("log")
ax2.set_xlim(nu_b_fit.min(), nu_b_fit.max())
ax2.set_xlabel(r"$\nu$ / $\unit{\hertz}$")
ax2.set_ylabel(r"$A(\nu)/U_0$")
ax2.grid(True, which="both", linestyle=":", linewidth=0.6)
ax2.legend()
fig2.savefig("build/v353_amplitude_frequenz")

# 2. 4c)
nu_c = np.array([300.0, 430.0, 615.0, 885.0, 1275.0, 1830.0, 2635.0, 3790.0, 5450.0, 7850.0, 11290.0, 16240.0, 23360.0, 33600.0, 48330.0, 69500.0, 100000.0])
phi_c = np.array([0.28274, 0.40527, 0.46370, 0.66727, 0.80111, 1.03484, 1.07619, 1.25020, 1.36973, 1.38104, 1.48968, 1.53058, 1.46779, 1.47781, 1.51833, 1.48472, 1.50796])


def phase_model(nu, tau):
    return np.arctan(2.0 * np.pi * nu * tau)


popt_c, pcov_c = curve_fit(phase_model, nu_c, phi_c, p0=[2e-4])
tau_c = popt_c[0]
u_tau_c = np.sqrt(pcov_c[0, 0])
print(f"tau_c = ({tau_c * 1e6:.2f} +/- {u_tau_c * 1e6:.2f}) µs")

nu_c_fit = np.geomspace(nu_c.min() * 0.8, nu_c.max() * 1.2, 400)
phi_c_fit = phase_model(nu_c_fit, tau_c)

fig3, ax3 = plt.subplots()
ax3.scatter(nu_c, phi_c, label=r"Messwerte $\varphi(\nu)$")
ax3.plot(nu_c_fit, phi_c_fit, color="tab:red", label=rf"Fit ($\tau_3 = ({tau_c * 1e6:.1f} \pm {u_tau_c * 1e6:.1f})\,\unit{{\micro\second}}$)",)

ax3.set_xscale("log")
ax3.set_xlim(nu_c_fit.min(), nu_c_fit.max())
ax3.set_xlabel(r"$\nu$ / $\unit{\hertz}$")
ax3.set_ylabel(r"$\varphi$ / $\unit{\radian}$")
ax3.grid(True, which="both", linestyle=":", linewidth=0.6)
ax3.legend()
fig3.savefig("build/v353_phase_frequenz")

# 3. 4d)
tau_rc = tau_b

# Theo Kurve in Polarkoordinaten
nu_theo = np.geomspace(1.0, 1e6, 500)
omega_theo = 2.0 * np.pi * nu_theo
r_theo = 1.0 / np.sqrt(1.0 + (omega_theo * tau_rc) ** 2)
theta_theo = np.arctan(omega_theo * tau_rc)  # im Bogenmaß (rad)

nu_common = np.array([300.0, 430.0, 615.0, 885.0, 1275.0, 1830.0, 2635.0, 3790.0, 5450.0, 7850.0, 11290.0, 16240.0, 23360.0, 33600.0, 48330.0, 69500.0, 100000.0])
A_common = np.array([4.90, 4.80, 4.20, 3.80, 3.30, 2.60, 2.00, 1.50, 1.00, 0.725, 1.00, 0.64, 0.48, 0.34, 0.23, 0.16, 0.115])
r_meas = A_common / 5.0
theta_meas = np.array([0.28274, 0.40527, 0.46370, 0.66727, 0.80111, 1.03484, 1.07619, 1.25020, 1.36973, 1.38104, 1.48968, 1.53058, 1.46779, 1.47781, 1.51833, 1.48472, 1.50796])

fig_pol, ax_pol = plt.subplots(subplot_kw={"projection": "polar"})
ax_pol.plot(
    theta_theo,
    r_theo,
    color="tab:red",
    label=rf"Theorie ($\tau = {tau_rc * 1e6:.1f}\,\unit{{\micro\second}}$)",
)
ax_pol.scatter(
    theta_meas,
    r_meas,
    color="tab:blue",
    zorder=3,
    label=r"Messwerte $\{A(\nu_i)/U_0, \varphi(\nu_i)\}$",
)
ax_pol.set_thetamin(0)
ax_pol.set_thetamax(90)
ax_pol.set_rmax(1.1)
ax_pol.legend(loc="upper right", bbox_to_anchor=(1.25, 1.1))
fig_pol.savefig("build/v353_polar_amplitude_phase")