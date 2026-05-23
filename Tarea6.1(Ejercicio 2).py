import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# Parámetros físicos
g = 9.81   # gravedad (m/s^2)
m = 2.0    # masa (kg)
k = 0.5    # coeficiente de resistencia (kg/s)

# Definición de la EDO: dv/dt = g - (k/m)v
def f(t, v):
    return g - (k/m)*v

# Condiciones iniciales
t0 = 0
v0 = 0
tf = 10
n = 50  # número de pasos
h = (tf - t0) / n

# Inicialización de listas para almacenar resultados
t_vals = [t0]
v_vals = [v0]

# Método de Euler
t = t0
v = v0
for i in range(n):
    v = v + h * f(t, v)
    t = t + h
    t_vals.append(t)
    v_vals.append(v)

# Solución analítica
def v_analitica(t):
    return (m*g/k) * (1 - np.exp(-(k/m)*t))

v_exact = v_analitica(np.array(t_vals))

# Cálculo de errores
errores = np.abs(np.array(v_vals) - v_exact)

# Guardar resultados en archivo CSV
data = {
    "t": t_vals,
    "v_aproximada": v_vals,
    "v_exacta": v_exact,
    "Error_abs": errores
}
df = pd.DataFrame(data)
csv_path = "euler_caida_libre.csv"
df.to_csv(csv_path, index=False)

# Gráfica de la solución aproximada vs exacta
plt.figure(figsize=(8, 5))
plt.plot(t_vals, v_vals, 'o-', label='Solución aproximada (Euler)', color='blue')
plt.plot(t_vals, v_exact, '-', label='Solución analítica', color='red')
plt.title('Caída libre con resistencia del aire - Método de Euler')
plt.xlabel('t (s)')
plt.ylabel('Velocidad v(t) [m/s]')
plt.grid(True)
plt.legend()
plt.savefig("euler_caida_libre_solucion.png")
plt.show()

# Gráfica de errores
plt.figure(figsize=(8, 5))
plt.plot(t_vals, errores, 'o-', color='green', label='Error absoluto')
plt.title('Error absoluto en función de las iteraciones')
plt.xlabel('Iteración')
plt.ylabel('Error')
plt.grid(True)
plt.legend()
plt.savefig("euler_caida_libre_errores.png")
plt.show()
