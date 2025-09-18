# Linear model and graphical solution for the described investment problem

import numpy as np
import matplotlib.pyplot as plt

# Given data
PV_total = 80000.0
cap_tesouro = 32000.0
target_FV = 40000.0
i_cdb_m = 0.01                    # 1% a.m.
n = 6                             # 6 months
i_tesouro_aa = 0.1376             # 13.76% a.a. with semiannual coupons

# Effective 6-month growth factors (constants for linear model)
a1 = (1 + i_cdb_m) ** n           # CDB growth over 6 months
# Assume "juros semestrais" = nominal 13.76% a.a. split in two coupons => 6.88% in 6 months (no compounding within 6 months)
a2 = 1 + i_tesouro_aa / 2

# Solve "minimum investment to meet the withdrawal" (primary objective)
# Minimize X1 + X2 subject to a1*X1 + a2*X2 >= target_FV, 0<=X1, 0<=X2<=cap_tesouro, X1+X2<=PV_total
# Because a2 > a1, to minimize principal we first use as much as possible of X2, then complement with X1.

# First try to meet target only with treasury within its cap
X2_max = cap_tesouro
FV2_with_cap = a2 * X2_max

if FV2_with_cap >= target_FV:
    # Possible to meet target using only treasury within cap
    X2_star = target_FV / a2
    X1_star = 0.0
else:
    # Use full treasury cap and complement with CDB
    X2_star = X2_max
    X1_star = (target_FV - a2 * X2_star) / a1

# Check budget
if X1_star + X2_star > PV_total:
    budget_feasible = False
else:
    budget_feasible = True

FV_at_solution = a1 * X1_star + a2 * X2_star
invested_min = X1_star + X2_star

# Prepare a simple 2D feasible-region plot
# Axes: X1 (CDB) on x-axis, X2 (Tesouro) on y-axis
x1_vals = np.linspace(0, PV_total, 1000)

# Constraint lines
# a1*X1 + a2*X2 = target_FV  ->  X2 = (target_FV - a1*X1)/a2
x2_fv_line = (target_FV - a1 * x1_vals) / a2
x2_fv_line[x2_fv_line < -1e9] = np.nan  # hide far negatives

# X1 + X2 = PV_total -> X2 = PV_total - X1
x2_budget_line = PV_total - x1_vals

# Plot
plt.figure(figsize=(8, 6))
plt.plot(x1_vals, x2_fv_line, label="a1·X1 + a2·X2 = 40.000 (meta de resgate)")
plt.plot(x1_vals, x2_budget_line, label="X1 + X2 = 80.000 (orçamento)")
plt.axhline(cap_tesouro, linestyle="--", label="X2 = 32.000 (teto Tesouro)")
plt.axhline(0, linewidth=1)
plt.axvline(0, linewidth=1)

# Mark the optimal point for the "minimum investment" objective
plt.scatter([X1_star], [X2_star], s=60, label="Solução de menor investimento", zorder=5)
plt.text(X1_star, X2_star, f"  (X1={X1_star:,.2f}, X2={X2_star:,.2f})", fontsize=9)

plt.xlim(0, PV_total)
plt.ylim(0, max(cap_tesouro*1.1, np.nanmax(x2_fv_line[np.isfinite(x2_fv_line)])*1.1))
plt.xlabel("X1 = Investimento em CDB (R$)")
plt.ylabel("X2 = Investimento em Tesouro (R$)")
plt.title("Modelo linear e solução gráfica (6 meses)")
plt.legend(loc="upper right")
plt.tight_layout()

print("Parâmetros do modelo:")
print(f"a1 = (1+0,01)^6 = {a1:.9f}")
print(f"a2 = 1 + 13,76%/2 = {a2:.6f}")
print("\nSolução (minimizar X1+X2 sujeito ao resgate de R$ 40.000):")
print(f"X1* = {X1_star:,.2f}  (CDB)")
print(f"X2* = {X2_star:,.2f}  (Tesouro)")
print(f"Investimento total mínimo = {invested_min:,.2f}")
print(f"Valor futuro aos 6 meses = {FV_at_solution:,.2f}")
print(f"Respeita orçamento de R$ 80.000? {'Sim' if budget_feasible else 'Não'}")

plt.show()
