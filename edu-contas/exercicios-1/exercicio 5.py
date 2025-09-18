# ex5

import numpy as np
import matplotlib.pyplot as plt

# Cria a malha de pontos (x, y)
x = np.linspace(0, 20, 400)
y = np.linspace(0, 20, 400)
X, Y = np.meshgrid(x, y)

# Restrições
R1 = -X + Y <= 2
R2 = X <= 5
R3 = Y <= 6
R4 = 3*X + 5*Y >= 15
R5 = 5*X + 4*Y >= 20
R6 = (X >= 0) & (Y >= 0)

# Interseção das regiões
region = R1 & R2 & R3 & R4 & R5 & R6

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
plt.plot(x, (2 + x), label="-x1 + x2 <= 2", color="blue")
plt.plot(np.full_like(y, 5), y, label="x1 <= 5", color="orange")  # linha vertical x=5
plt.plot(x, np.full_like(x, 6), label="x2 <= 6", color="gray")    # linha horizontal y=6
plt.plot(x, (15 -3*x) / 5, label="3x1 + 5x2 >= 15", color="green")
plt.plot(x, (20 -5*x) / 4, label="5x1 + 4x2 >= 20", color="purple")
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