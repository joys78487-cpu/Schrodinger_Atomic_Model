import numpy as np
import matplotlib.pyplot as plt

# Generate random points in 3D space
N = 10000
x = np.random.uniform(-5, 5, N)
y = np.random.uniform(-5, 5, N)
z = np.random.uniform(-5, 5, N)

r = np.sqrt(x**2 + y**2 + z**2)

# Approximate 1s orbital probability density
probability = np.exp(-2 * r)

# Accept points based on probability
mask = np.random.random(N) < probability

x = x[mask]
y = y[mask]
z = z[mask]

# Plot
fig = plt.figure(figsize=(8, 8))
ax = fig.add_subplot(111, projection='3d')

ax.scatter(x, y, z, s=1, alpha=0.3)

ax.set_title("Hydrogen 1s Orbital Probability Cloud")
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")

plt.show()
plt.savefig("1s_orbital.png")