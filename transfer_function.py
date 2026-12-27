import control as ct
import matplotlib.pyplot as plt
import numpy as np

G = ct.tf([1], [1, 1, 10])

print("Transfer function:", G)
print("Poles:", ct.poles(G))

t = np.linspace(0, 15, 1501)

t, y = ct.step_response(10 * G, T=t)

plt.plot(t, y)
plt.xlabel("Time (s)")
plt.ylabel("Displacement (m)")
plt.title("Transfer function response")
plt.grid()
plt.show()