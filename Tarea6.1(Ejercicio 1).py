import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# Parámetros del circuito
R = 1000      # Ohm
C = 0.001     # Faradios
V_fuente = 5  # Voltios

# Definición de la EDO: dV/dt = (1/RC)(V_fuente - V)
def f(t, V):
    return (1/(R*C)) * (V_fuente - V)

# Condiciones iniciales
t0 = 0
V0 = 0
tf = 5
n = 20  # número de pasos
h = (tf - t0) / n

# Inicialización de listas para almacenar resultados
t_vals = [t0]
V_vals = [V0]

# Método de Euler
t = t0
V = V0
for i in range(n):
    V = V + h * f(t, V)
    t = t + h
    t_vals.append(t)
    V_vals.append(V)

# Solución analítica
def V_analitica(t):
    return V_fuente * (1 - np.exp(-t/(R*C)))

V_exact = V_analitica(np.array(t_vals))

# Cálculo de errores
errores = np.abs(np.array(V_vals) - V_exact)

# Guardar resultados en archivo CSV
data = {
    "t": t_vals,
    "V_aproximada": V_vals,
    "V_exacta": V_exact,
    "Error_abs": errores
}
df = pd.DataFrame(data)
csv_path = "euler_capacitor.csv"
df.to_csv(csv_path, index=False)

# Gráfica de la solución aproximada vs exacta
plt.figure(figsize=(8, 5))
plt.plot(t_vals, V_vals, 'o-', label='Solución aproximada (Euler)', color='blue')
plt.plot(t_vals, V_exact, '-', label='Solución analítica', color='red')
plt.title('Carga de un capacitor - Método de Euler')
plt.xlabel('t (s)')
plt.ylabel('Voltaje V(t) [V]')
plt.grid(True)
plt.legend()
plt.savefig("euler_capacitor_solucion.png")
plt.show()

# Gráfica de errores
plt.figure(figsize=(8, 5))
plt.plot(t_vals, errores, 'o-', color='green', label='Error absoluto')
plt.title('Error absoluto en función de las iteraciones')
plt.xlabel('Iteración')
plt.ylabel('Error')
plt.grid(True)
plt.legend()
plt.savefig("euler_capacitor_errores.png")
plt.show()
