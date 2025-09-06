import numpy as np
import matplotlib.pyplot as plt

def unit_step(n):
    """Generate a unit step signal"""
    return np.array([1 if i >= 0 else 0 for i in n])

def unit_impulse(n):
    """Generate a unit impulse signal"""
    return np.array([1 if i == 0 else 0 for i in n])

def ramp_signal(n):
    """Generate a ramp signal"""
    return np.array([i if i >= 0 else 0 for i in n])

# Range of n
n = np.arange(-10, 11)

# Signals
u = unit_step(n)
d = unit_impulse(n)
r = ramp_signal(n)

# Plotting
plt.figure(figsize=(12, 8))

plt.subplot(3, 1, 1)
plt.stem(n, u)
plt.title("Unit Step Signal u[n]")
plt.xlabel("n")
plt.ylabel("u[n]")
plt.grid(True)

plt.subplot(3, 1, 2)
plt.stem(n, d)
plt.title("Unit Impulse Signal δ[n]")
plt.xlabel("n")
plt.ylabel("δ[n]")
plt.grid(True)

plt.subplot(3, 1, 3)
plt.stem(n, r)
plt.title("Ramp Signal r[n]")
plt.xlabel("n")
plt.ylabel("r[n]")
plt.grid(True)

plt.tight_layout()
plt.show()
