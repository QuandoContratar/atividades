# usecase-fabrica

import numpy as np
import matplotlib.pyplot as plt

# Cria a malha de pontos (x, y)
x = np.linspace(0, 20, 400)
y = np.linspace(0, 20, 400)
X, Y = np.meshgrid(x, y)

# Restrições
R1 = 8*X + 2*Y >= 16
R2 = X + Y >= 6
R3 = 2*X + 7*Y >= 28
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
plt.plot(x, (16 - 8*x) / 2, label="8X1 + 2X2 >= 16", color="blue")
plt.plot(x, 6 - x, label="X1 + X2 >= 6", color="green")
plt.plot(x, (28 - 2*x) / 7, label="2X1 + 7X2 >=28", color="purple")
# plt.plot(x, f3(x), label="x + 3y = 9")
plt.plot(x, np.zeros_like(x), label="y = 0")  # eixo x
plt.plot(np.zeros_like(x), x, label="x = 0")  # eixo y

# Ajustes do gráfico
plt.xlim(0, 20)
plt.ylim(0, 20)
plt.xlabel(r'$x_1$')
plt.ylabel(r'$x_2$')
plt.grid(True)
plt.legend()
plt.show()