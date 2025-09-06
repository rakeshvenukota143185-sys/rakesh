import numpy as np
import matplotlib.pyplot as plt

def sine_wave(A, f, phi, t):
    t = np.asarray(t, dtype=float)
    return A * np.sin(2 * np.pi * f * t + phi)

def cosine_wave(A, f, phi, t):
    t = np.asarray(t, dtype=float)
    return A * np.cos(2 * np.pi * f * t + phi)

# Example usage
t = np.linspace(0, 1, 500)
s = sine_wave(1.0, 5.0, 0.0, t)
c = cosine_wave(1.0, 5.0, 0.0, t)
print(s[:6])
plt.plot(t, s); plt.show()
plt.plot(t, c); plt.show()
