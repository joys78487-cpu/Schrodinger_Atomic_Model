import numpy as np
import matplotlib.pyplot as plt

# Number of random points
N = 50000

# Random coordinates
x = np.random.uniform(-8, 8, N)
y = np.random.uniform(-8, 8, N)
z = np.random.uniform(-8, 8, N)

r = np.sqrt(x**2 + y**2 + z**2)

# Approximate 2pz orbital probability density
# ψ ∝ z * exp(-r/2)
psi = z * np.exp(-r/2)

probability = psi**2
probability /= probability.max()

# Rejection sampling
mask = np.random.random(N) < probability

x = x[mask]
y = y[mask]
z = z[mask]

# Plot
fig = plt.figure(figsize=(8, 8))
ax = fig.add_subplot(111, projection='3d')

ax.scatter(x, y, z, s=1, alpha=0.3)

ax.set_title("Hydrogen 2p Orbital")
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")

plt.show()
plt.savefig("2p_orbital.png")