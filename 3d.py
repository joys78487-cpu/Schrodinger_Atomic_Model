import numpy as np
import matplotlib.pyplot as plt

N = 100000

x = np.random.uniform(-8, 8, N)
y = np.random.uniform(-8, 8, N)
z = np.random.uniform(-8, 8, N)

r = np.sqrt(x**2 + y**2 + z**2)

# Approximate dxy wavefunction
psi = x * y * np.exp(-r/3)

probability = psi**2
probability /= probability.max()

mask = np.random.random(N) < probability

x = x[mask]
y = y[mask]
z = z[mask]

fig = plt.figure(figsize=(8,8))
ax = fig.add_subplot(111, projection='3d')

ax.scatter(x, y, z, s=1, alpha=0.25)

ax.set_title("3dxy Orbital")
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")

plt.show()
plt.savefig("3d_orbital.png")