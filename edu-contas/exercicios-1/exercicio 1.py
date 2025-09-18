# ex1

import numpy as np
import matplotlib.pyplot as plt
import sympy as sp

def restricao_para_funcao(expr, x_var='x', y_var='y'):
    # expr: expressão string, exemplo "-x + 2*y <= 4"
    x, y = sp.symbols(x_var + ' ' + y_var)
    # Remove o <= ou >= e pega só a igualdade
    eq = expr.replace('<=', '=').replace('>=', '=')
    # Cria a equação simbólica
    eq = sp.Eq(*sp.sympify(eq.split('=')))
    # Resolve para y
    sol = sp.solve(eq, y)
    # Retorna uma função lambda para y(x)
    return sp.lambdify(x, sol[0], 'numpy')

# Cria a malha de pontos (x, y)
x = np.linspace(-10, 30, 400)
y = np.linspace(-10, 30, 400)
X, Y = np.meshgrid(x, y)

# Restrições
R1 = -X + 2 * Y <= 4
R2 = X + 2 * Y <= 6
R3 = X + 3 * Y <= 9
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

f1 = restricao_para_funcao('-x + 2*y <= 4')
f2 = restricao_para_funcao('x + 2*y <= 6')
f3 = restricao_para_funcao('x + 3*y <= 9')

# Linhas das restrições
plt.plot(x, f1(x), label="-x + 2y = 4")
plt.plot(x, f2(x), label="x + 2y = 6")
plt.plot(x, f3(x), label="x + 3y = 9")
plt.plot(x, np.zeros_like(x), label="y = 0")  # eixo x
plt.plot(np.zeros_like(x), x, label="x = 0")  # eixo y

# Ajustes do gráfico
plt.xlim(-2, 20)
plt.ylim(-2, 20)
plt.xlabel("x")
plt.ylabel("y")
plt.legend()
plt.show()