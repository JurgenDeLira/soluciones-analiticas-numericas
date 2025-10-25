# Actividad 2: Comparar solución analítica vs. numérica (Euler)
# EDO separable: y' = -2y,  y(0) = 1  → exacta: y(t) = e^{-2t}
# Intervalo: [0,1], paso h = 0.2

import math
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

def f(t, y):
    return -2.0 * y

def exact_solution(t):
    return math.exp(-2.0 * t)

def euler(f, y0, t0, t_end, h):
    ts, ys = [t0], [y0]
    t, y = t0, y0
    while t < t_end - 1e-12:
        y = y + h * f(t, y)      # Euler explícito
        t = round(t + h, 10)
        ts.append(t); ys.append(y)
    return np.array(ts), np.array(ys)

if __name__ == "__main__":
    t0, y0, t_end, h = 0.0, 1.0, 1.0, 0.2
    ts, y_euler = euler(f, y0, t0, t_end, h)
    y_exact = np.exp(-2.0 * ts)
    err = np.abs(y_exact - y_euler)

    # Tabla de resultados
    df = pd.DataFrame({"t": ts, "y_euler": y_euler, "y_exacta": y_exact, "error_abs": err})
    df.to_csv("tabla_resultados.csv", index=False)
    print(df.to_string(index=False))

    # Gráfica (1 figura, sin estilos ni colores explícitos)
    t_fino = np.linspace(t0, t_end, 200)
    y_fino = np.exp(-2.0 * t_fino)
    plt.figure()
    plt.plot(t_fino, y_fino, label="Exacta y(t)=e^{-2t}")
    plt.plot(ts, y_euler, marker="o", linestyle="--", label="Euler h=0.2")
    plt.xlabel("t"); plt.ylabel("y(t)"); plt.title("Comparación: solución exacta vs. Euler")
    plt.legend(); plt.grid(True)
    plt.savefig("comparacion.png", bbox_inches="tight")
