# ex3

import numpy as np
import matplotlib.pyplot as plt
import sympy as sp

# Cria a malha de pontos (x, y)
x = np.linspace(0, 10, 400)
y = np.linspace(0, 10, 400)
X, Y = np.meshgrid(x, y)

# Restrições
R1 = X + 3*Y <= 9
R2 = -X + 2*Y <= 4
R3 = X + Y <= 6
R4 = (X >= 0) & (Y >= 0)

# Interseção das regiões
region = R1 & R2 & R3 & R4

# Plot
plt.figure(figsize=(6, 6))
plt.imshow(
    region.astype(int),
    extent=(x.min(), x.max(), y.min(), y.max()),
    origin="lower",
    cmap="Blues",
    alpha=0.5,
)

# f1 = restricao_para_funcao('-x + 2*y <= 4')
# f2 = restricao_para_funcao('x + 2*y <= 6')
# f3 = restricao_para_funcao('x + 3*y <= 9')

# Linhas das restrições
plt.plot(x, (9 - x) / 3, label="x1 + 3x2 <= 9", color="blue")
plt.plot(x, (4 + x) / 2, label="-x1 +2x2 <= 4", color="orange")
plt.plot(x, 6 - x, label="x1 + x2 <= 6", color="green")
# plt.plot(x, f3(x), label="x + 3y = 9")
plt.plot(x, np.zeros_like(x), label="y = 0")  # eixo x
plt.plot(np.zeros_like(x), x, label="x = 0")  # eixo y

# Ajustes do gráfico
plt.xlim(0, 10)
plt.ylim(0, 10)
plt.xlabel(r'$x_1$')
plt.ylabel(r'$x_2$')
plt.grid(True)
plt.legend()
plt.show()