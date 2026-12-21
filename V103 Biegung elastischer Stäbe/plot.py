import matplotlib as mpl
mpl.use("pdf")
mpl.rcParams["backend"] = "pdf"
mpl.rcParams["text.parse_math"] = True
mpl.rcParams["pgf.texsystem"] = "pdflatex"
mpl.rcParams["pgf.preamble"] = ""

import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import curve_fit

g = 9.81
m_last = 0.350
dm_last = 0.001
F = m_last * g
dF = dm_last * g

# 1e-... für Umrechnung nutzen!!!

# Messuhr-Unsicherheit
dD_single = 0.005
dD = np.sqrt(2) * dD_single

# Maßband-Unsicherheiten
dL = 1.0 
dx = 1.0 
dd = 0.5

def linear_model(X, m, b):
    return m * X + b

# 1. Einseitig (Runde Stäbe: Aluminium & Eisen)
# Stab 1: Aluminium
L_ges_1 = 592.0   
m_stab_1 = 0.1294 
d_1 = 10.0        
L_1 = 539.0

x_1 = np.arange(30.0, 451.0, 30.0)
D0_1 = np.array([11.16, 11.16, 11.17, 11.17, 11.17, 11.17, 11.17, 11.16, 11.16, 11.16, 11.13, 11.12, 11.11, 11.07, 10.83])
DM_1 = np.array([11.15, 11.15, 11.15, 11.14, 10.96, 10.64, 10.31, 9.91,  9.54,  9.13,  8.70,  8.24,  7.69,  7.19,  6.68])
D_1 = D0_1 - DM_1

# Stab 2: Eisen
L_ges_2 = 601.0
m_stab_2 = 0.3644
d_2 = 10.0
L_2 = 545.0

x_2 = np.arange(30.0, 451.0, 30.0)
D0_2 = np.array([11.15, 11.16, 11.16, 11.15, 11.16, 11.16, 11.15, 11.11, 11.03, 10.93, 10.82, 10.71, 10.59, 10.48, 10.32])
DM_2 = np.array([11.15, 11.15, 11.15, 11.15, 11.10, 10.93, 10.75, 10.56, 10.34, 10.11, 9.93,  9.68,  9.44,  9.16,  8.86])
D_2 = D0_2 - DM_2

def eval_einseitig(name, x, D, L, d, F, dF, dL, dx, dd, dD):
    X = L * x**2 - (x**3) / 3.0
    # Fehlerfortpflanzung auf X für Fit
    dX = np.sqrt((x**2 * dL)**2 + ((2 * L * x - x**2) * dx)**2)
    
    popt, pcov = curve_fit(linear_model, X, D, sigma=np.full_like(D, dD), absolute_sigma=True)
    m_fit, b_fit = popt
    dm_fit, db_fit = np.sqrt(np.diag(pcov))
    
    # Flächenträgheitsmoment
    I = np.pi * d**4 / 64.0
    dI = np.pi * d**3 / 16.0 * dd
    
    E_MPa = F / (2.0 * m_fit * I)
    E_GPa = E_MPa * 1e-3
    dE_GPa = E_GPa * np.sqrt((dF / F)**2 + (dm_fit / m_fit)**2 + (dI / I)**2)
    
    print(f"Einseitig: {name}")
    print(f"Steigung m = ({m_fit:.4e} +/- {dm_fit:.4e}) mm^-2")
    print(f"Achsenabschnitt b = ({b_fit:.4f} +/- {db_fit:.4f}) mm")
    print(f"E-Modul = ({E_GPa:.2f} +/- {dE_GPa:.2f}) GPa\n")
    return X, dX, D, popt, E_GPa, dE_GPa

X1, dX1, D1, popt1, E1, dE1 = eval_einseitig("Aluminium (rund)", x_1, D_1, L_1, d_1, F, dF, dL, dx, dd, dD)
X2, dX2, D2, popt2, E2, dE2 = eval_einseitig("Eisen (rund)", x_2, D_2, L_2, d_2, F, dF, dL, dx, dd, dD)

# Plot 1: Einseitig
fig, ax = plt.subplots(figsize=(7.5, 4.8))
for X, dX, D, popt, label, color, marker in [
    (X1, dX1, D1, popt1, f"Aluminium ($E = ({E1:.1f} \\pm {dE1:.1f})\\,\\mathrm{{GPa}}$)", "tab:blue", "o"),
    (X2, dX2, D2, popt2, f"Eisen ($E = ({E2:.1f} \\pm {dE2:.1f})\\,\\mathrm{{GPa}}$)", "tab:red", "s"),
]:
    X_plot = X * 1e-6
    dX_plot = dX * 1e-6
    ax.errorbar(
        X_plot, D, xerr=dX_plot, yerr=dD,
        fmt=marker, color=color, capsize=3, markersize=5,
        label=f"Messwerte {label}",
    )
    x_line = np.linspace(0.0, max(X) * 1.05, 200)
    ax.plot(
        x_line * 1e-6, linear_model(x_line, *popt), "-",
        color=color, linewidth=1.8, alpha=0.9,
        label=f"Fit {label.split(' ')[0]} ($b = {popt[1]:.3f}\\,\\mathrm{{mm}}$)",
    )

x_min = 0.0
x_max = max(max(X1), max(X2)) * 1.03
ax.set_xlim(x_min * 1e-6, x_max * 1e-6)
ax.set_xlabel(r"$X = L x^2 - \frac{1}{3}x^3$ in $10^6\,\mathrm{mm}^3$")
ax.set_ylabel(r"Durchbiegung $D(x)$ in $\mathrm{mm}$")
ax.set_title("Einseitige Einspannung: Durchbiegung und Ausgleichsgeraden")
ax.grid(True, linestyle=":", alpha=0.5)
ax.legend(fontsize=9)
fig.tight_layout()
plt.savefig("build/v103_plot_einseitig.pdf")

# 2. Zweiseitig (Rechteckstäbe: Messing & Kupfer)
x_B = np.array([247.0, 222.0, 197.0, 172.0, 147.0, 122.0, 97.0, 72.0, 47.0, 28.0])

# Stab 3: Messing
L_3 = 552.0
a_3 = 10.0
D0_3 = np.array([10.62, 10.83, 10.92, 11.04, 11.10, 11.14, 11.14, 11.15, 11.15, 11.16])
DM_3 = np.array([10.56, 10.65, 10.77, 10.99, 11.08, 11.14, 11.15, 11.16, 11.16, 11.16])
D_3 = D0_3 - DM_3

# Stab 4: Kupfer
L_4 = 553.0
a_4 = 10.0
D0_4 = np.array([11.12, 11.14, 11.15, 11.15, 11.15, 11.16, 11.16, 11.16, 11.17, 11.17])
DM_4 = np.array([11.10, 11.12, 11.15, 11.15, 11.16, 11.15, 11.16, 11.16, 11.16, 11.16])
D_4 = D0_4 - DM_4

def eval_zweiseitig(name, x, D, L, a, F, dF, dL, dx, da, dD):
    X = 3.0 * L**2 * x - 4.0 * x**3
    dX = np.sqrt((6.0 * L * x * dL)**2 + ((3.0 * L**2 - 12.0 * x**2) * dx)**2)
    
    popt, pcov = curve_fit(linear_model, X, D, sigma=np.full_like(D, dD), absolute_sigma=True)
    m_fit, b_fit = popt
    dm_fit, db_fit = np.sqrt(np.diag(pcov))
    
    I = a**4 / 12.0
    dI = a**3 / 3.0 * da
    
    E_MPa = F / (48.0 * m_fit * I)
    E_GPa = E_MPa * 1e-3
    dE_GPa = E_GPa * np.sqrt((dF / F)**2 + (dm_fit / m_fit)**2 + (dI / I)**2)
    
    print(f"Zweiseitig: {name}")
    print(f"Steigung m = ({m_fit:.4e} +/- {dm_fit:.4e}) mm^-2")
    print(f"Achsenabschnitt b = ({b_fit:.4f} +/- {db_fit:.4f}) mm")
    print(f"E-Modul = ({E_GPa:.2f} +/- {dE_GPa:.2f}) GPa\n")
    return X, dX, D, popt, E_GPa, dE_GPa

X3, dX3, D3, popt3, E3, dE3 = eval_zweiseitig("Messing (rechteckig)", x_B, D_3, L_3, a_3, F, dF, dL, dx, dd, dD)
X4, dX4, D4, popt4, E4, dE4 = eval_zweiseitig("Kupfer (rechteckig)", x_B, D_4, L_4, a_4, F, dF, dL, dx, dd, dD)

# Plot 2: Zweiseitige Auflage
fig, ax = plt.subplots(figsize=(7.5, 4.8))

x_min = 0.0
x_max = max(max(X3), max(X4)) * 1.05
x_line = np.linspace(x_min, x_max, 200)

# Messing
ax.errorbar(
    X3 * 1e-6, D3, xerr=dX3 * 1e-6, yerr=dD,
    fmt="o", color="tab:orange", capsize=3, markersize=5,
    label=f"Messwerte Messing ($E = ({E3:.1f} \\pm {dE3:.1f})\\,\\mathrm{{GPa}}$)"
)
ax.plot(
    x_line * 1e-6, linear_model(x_line, *popt3), "-",
    color="tab:orange", linewidth=1.8, alpha=0.9,
    label=f"Fit Messing ($b = {popt3[1]:.3f}\\,\\mathrm{{mm}}$)"
)

# Kupfer (Fit nicht aussagekräftig)
ax.errorbar(
    X4 * 1e-6, D4, xerr=dX4 * 1e-6, yerr=dD,
    fmt="^", color="tab:green", capsize=3, markersize=5,
    label="Messwerte Kupfer ($D \\approx \\Delta D$)"
)
ax.plot(
    x_line * 1e-6, linear_model(x_line, *popt4), "-",
    color="tab:green", linewidth=1.5, alpha=0.6,
    label="Fit Kupfer (verworfen, $m \\approx 0$)"
)

ax.set_xlim(x_min * 1e-6, x_max * 1e-6)
ax.set_xlabel(r"$X = 3 L^2 x_B - 4 x_B^3$ in $10^6\,\mathrm{mm}^3$")
ax.set_ylabel(r"Durchbiegung $D(x_B)$ in $\mathrm{mm}$")
ax.set_title("Zweiseitige Auflage: Durchbiegung (rechte Stabhälfte)")
ax.grid(True, linestyle=":", alpha=0.5)
ax.legend(fontsize=9)
fig.tight_layout()
plt.savefig("build/v103_plot_zweiseitig.pdf", bbox_inches="tight")

# 3. Schallgedöns
# t_20 entspricht der 20-fachen einfachen Stablänge (10 Hin- und Rückläufe)
proben_schall = [
    {
        "name": "Aluminium (rund)",
        "L_ges": 592.0e-3,
        "m": 0.1294,
        "V": np.pi * (5.0e-3)**2 * 592.0e-3,
        "dV_rel": np.sqrt((2 * 0.5 / 10.0)**2 + (1.0 / 592.0)**2),
        "t20_us": np.array([2319, 2323, 2322, 2319, 2323]),
        "E_stat": E1, "dE_stat": dE1,
        "E_lit": 70.0
    },
    {
        "name": "Eisen (rund)",
        "L_ges": 601.0e-3,
        "m": 0.3644,
        "V": np.pi * (5.0e-3)**2 * 601.0e-3,
        "dV_rel": np.sqrt((2 * 0.5 / 10.0)**2 + (1.0 / 601.0)**2),
        "t20_us": np.array([2333, 2337, 2331, 2330, 2336]),
        "E_stat": E2, "dE_stat": dE2,
        "E_lit": 210.0
    },
    {
        "name": "Messing (rechteckig)",
        "L_ges": 602.0e-3,
        "m": 0.5025,
        "V": (10.0e-3)**2 * 602.0e-3,
        "dV_rel": np.sqrt((2 * 0.5 / 10.0)**2 + (1.0 / 602.0)**2),
        # Ausreißer 3972 wird gefiltert
        "t20_us": np.array([3571, 3569, 3571, 3571]),
        "E_stat": E3, "dE_stat": dE3,
        "E_lit": 100.0
    },
    {
        "name": "Kupfer (rechteckig)",
        "L_ges": 601.0e-3,   # m
        "m": 0.5353,         # kg
        "V": (10.0e-3)**2 * 601.0e-3,
        "dV_rel": np.sqrt((2 * 0.5 / 10.0)**2 + (1.0 / 601.0)**2),
        # Ausreißer 2924 und 2925 werden gefiltert
        "t20_us": np.array([3245, 3249, 3243]),
        "E_stat": E4, "dE_stat": dE4,
        "E_lit": 120.0
    }
]

print("Schallgeschwindigkeiten & Vergleich")
names, E_stats, dE_stats, E_dyns, dE_dyns, E_lits = [], [], [], [], [], []

for p in proben_schall:
    rho = p["m"] / p["V"]
    drho = rho * np.sqrt((0.0001 / p["m"])**2 + p["dV_rel"]**2)
    
    t20_mean = np.mean(p["t20_us"]) * 1e-6  # s
    # Standardabweichung des Mittelwerts + Fehler
    dt20 = np.sqrt((np.std(p["t20_us"], ddof=1) / np.sqrt(len(p["t20_us"])))**2 + 1.0**2) * 1e-6
    
    c = (20.0 * p["L_ges"]) / t20_mean
    dc = c * np.sqrt((1.0e-3 / p["L_ges"])**2 + (dt20 / t20_mean)**2)
    
    E_dyn_GPa = (rho * c**2) * 1e-9
    dE_dyn_GPa = E_dyn_GPa * np.sqrt((drho / rho)**2 + (2 * dc / c)**2)
    
    print(f"{p['name']}:")
    print(f"rho = ({rho:.0f} +/- {drho:.0f}) kg/m^3")
    print(f"c = ({c:.0f} +/- {dc:.0f}) m/s")
    print(f"E_dyn = ({E_dyn_GPa:.2f} +/- {dE_dyn_GPa:.2f}) GPa")
    print(f"E_stat = ({p['E_stat']:.2f} +/- {p['dE_stat']:.2f}) GPa | Lit: {p['E_lit']} GPa\n")
    
    names.append(p["name"].replace(" ", "\n"))
    E_stats.append(p["E_stat"])
    dE_stats.append(p["dE_stat"])
    E_dyns.append(E_dyn_GPa)
    dE_dyns.append(dE_dyn_GPa)
    E_lits.append(p["E_lit"])

# Plot 3: Methodenvergleich
x_idx = np.arange(len(names))
width = 0.26

# Stab 4 (Kupfer): statischer Wert nicht auswertbar
E_stats_plot = list(E_stats)
dE_stats_plot = list(dE_stats)
kupfer_idx = 3
E_stats_plot[kupfer_idx] = 0.0
dE_stats_plot[kupfer_idx] = 0.0

fig, ax = plt.subplots(figsize=(8.0, 4.8))
ax.bar(
    x_idx - width, E_stats_plot, width,
    yerr=dE_stats_plot, capsize=4,
    label="Statisch (Biegung)", color="steelblue",
)
ax.bar(
    x_idx, E_dyns, width,
    yerr=dE_dyns, capsize=4,
    label="Dynamisch (Schall)", color="darkorange",
)
ax.bar(
    x_idx + width, E_lits, width,
    label="Literaturwert (Richtwert)", color="seagreen", alpha=0.85,
)

ax.annotate(
    "stat. Fit\nverworfen",
    xy=(kupfer_idx - width, 2.0),
    xytext=(kupfer_idx - width, 38.0),
    ha="center", va="bottom", fontsize=8.5, color="steelblue",
    arrowprops=dict(arrowstyle="->", color="steelblue", lw=1.0),
)

ax.set_ylabel(r"Elastizitätsmodul $E$ in $\mathrm{GPa}$")
ax.set_title("Vergleich der ermittelten Elastizitätsmoduln mit Literaturwerten")
ax.set_xticks(x_idx)
ax.set_xticklabels(names)
ax.set_ylim(0, 260)
ax.grid(True, axis="y", linestyle=":", alpha=0.5)
ax.legend()
fig.tight_layout()
plt.savefig("build/v103_plot_vergleich.pdf", bbox_inches="tight")