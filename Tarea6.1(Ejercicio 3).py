import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# Parámetros del problema
T0 = 90       # Temperatura inicial (°C)
T_amb = 25    # Temperatura ambiente (°C)
k = 0.07      # Constante de enfriamiento
t0 = 0
tf = 30       # Intervalo en minutos
n = 30        # Número de pasos
h = (tf - t0) / n

# Definición de la EDO: dT/dt = -k(T - T_amb)
def f(t, T):
    return -k * (T - T_amb)

# Inicialización de listas para almacenar resultados
t_vals = [t0]
T_vals = [T0]

# Método de Euler
t = t0
T = T0
for i in range(n):
    T = T + h * f(t, T)
    t = t + h
    t_vals.append(t)
    T_vals.append(T)

# Solución analítica
def T_analitica(t):
    return T_amb + (T0 - T_amb) * np.exp(-k*t)

T_exact = T_analitica(np.array(t_vals))

# Cálculo de errores
errores = np.abs(np.array(T_vals) - T_exact)

# Guardar resultados en archivo CSV
data = {
    "t": t_vals,
    "T_aproximada": T_vals,
    "T_exacta": T_exact,
    "Error_abs": errores
}
df = pd.DataFrame(data)
csv_path = "euler_enfriamiento.csv"
df.to_csv(csv_path, index=False)

# Gráfica de la solución aproximada vs exacta
plt.figure(figsize=(8, 5))
plt.plot(t_vals, T_vals, 'o-', label='Solución aproximada (Euler)', color='blue')
plt.plot(t_vals, T_exact, '-', label='Solución analítica', color='red')
plt.title('Enfriamiento de un cuerpo - Método de Euler')
plt.xlabel('t (min)')
plt.ylabel('Temperatura T(t) [°C]')
plt.grid(True)
plt.legend()
plt.savefig("euler_enfriamiento_solucion.png")
plt.show()

# Gráfica de errores
plt.figure(figsize=(8, 5))
plt.plot(t_vals, errores, 'o-', color='green', label='Error absoluto')
plt.title('Error absoluto en función de las iteraciones')
plt.xlabel('Iteración')
plt.ylabel('Error')
plt.grid(True)
plt.legend()
plt.savefig("euler_enfriamiento_errores.png")
plt.show()
