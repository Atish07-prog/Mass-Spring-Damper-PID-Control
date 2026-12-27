import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

# System parameters
m = 1
c = 1
k = 10
F = 10

# Differential equations
def system(t, state):
    x, v = state

    dxdt = v
    dvdt = (F - c*v - k*x) / m

    return [dxdt, dvdt]

# Initial conditions
initial_state = [0, 0]

# Simulation time
t = np.linspace(0, 15, 1501)

# Numerical solution
sol = solve_ivp(
    system,
    [0, 15],
    initial_state,
    t_eval=t,
    rtol=1e-8,
    atol=1e-10
)

x = sol.y[0]
v = sol.y[1]

# Displacement plot
plt.figure()
plt.plot(sol.t, x, label="Displacement")
plt.axhline(F/k, linestyle="--", label="Equilibrium")
plt.xlabel("Time (s)")
plt.ylabel("Displacement (m)")
plt.title("Open-loop displacement response")
plt.legend()
plt.grid()
plt.show()

# Velocity plot
plt.figure()
plt.plot(sol.t, v)
plt.xlabel("Time (s)")
plt.ylabel("Velocity (m/s)")
plt.title("Velocity response")
plt.grid()
plt.show()
