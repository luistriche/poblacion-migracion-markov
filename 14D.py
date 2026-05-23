import numpy as np
import matplotlib.pyplot as plt

# -------------------------------
# Gráfica 1: Transformación lineal (composición)
# -------------------------------
T = np.array([[-1, 0.5],
              [0,  1]])

square = np.array([[0, 0], [1, 0], [1, 1], [0, 1], [0, 0]])
transformed = square @ T.T

plt.figure(figsize=(8, 4))
plt.subplot(1, 2, 1)
plt.plot(square[:,0], square[:,1], 'b-o', label='Original')
plt.title('Cuadrado original')
plt.axis('equal')
plt.grid(True)
plt.xlim(-1, 2)
plt.ylim(-0.5, 1.5)

plt.subplot(1, 2, 2)
plt.plot(transformed[:,0], transformed[:,1], 'r-o', label='Transformado')
plt.title('Composición: trasquilado + reflexión')
plt.axis('equal')
plt.grid(True)
plt.xlim(-1.5, 1.5)
plt.ylim(-0.5, 1.5)
plt.tight_layout()
plt.savefig('transformacion.png', dpi=150)
plt.show()

# -------------------------------
# Gráfica 2: Migración poblacional
# -------------------------------
M = np.array([[0.95, 0.03],
              [0.05, 0.97]])
x0 = np.array([600000, 400000])
years = 30
pob = [x0]
for _ in range(years):
    pob.append(M @ pob[-1])
pob = np.array(pob)

plt.figure(figsize=(8, 5))
plt.plot(range(years+1), pob[:,0], 'b-', label='Ciudad')
plt.plot(range(years+1), pob[:,1], 'r-', label='Suburbios')
plt.xlabel('Años desde 2000')
plt.ylabel('Población')
plt.title('Modelo de migración')
plt.legend()
plt.grid(True)
plt.savefig('migracion.png', dpi=150)
plt.show()
