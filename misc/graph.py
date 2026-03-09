import numpy as np
import matplotlib.pyplot as plt

alpha_a = np.linspace(0, 10*np.pi, 1000)
P_values = [0.5, 2, 10]  # Different potential strengths

plt.figure(figsize=(10, 6))
for P in P_values:
    f = np.cos(alpha_a) + P * np.sin(alpha_a) / alpha_a
    plt.plot(alpha_a, f, label=f"P = {P}")

plt.axhline(y=1, color='k', linestyle='--', linewidth=0.7)
plt.axhline(y=-1, color='k', linestyle='--', linewidth=0.7)
plt.xlabel(r'$\alpha a$')
plt.ylabel(r'$f(\alpha a)$')
plt.title('Kronig-Penney Model: Band Structure')
plt.legend()
plt.grid(True)
plt.show()
