
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

# Physical parameters
m = 1
c = 1
k = 10

# Desired displacement
reference = 1

# Initial PID gains
Kp = 30
Ki = 20
Kd = 10

def system(t, state):

    x, v, integral = state

    error = reference - x

    # PID control law
    u = Kp*error + Ki*integral - Kd*v

    dxdt = v
    dvdt = (u - c*v - k*x) / m
    didt = error

    return [dxdt, dvdt, didt]

t = np.linspace(0, 15, 1501)

sol = solve_ivp(
    system,
    [0, 15],
    [0, 0, 0],
    t_eval=t,
    rtol=1e-8,
    atol=1e-10
)

x, v, integral = sol.y

error = reference - x

u = Kp*error + Ki*integral - Kd*v

# Displacement
plt.figure()
plt.plot(t, x, label="Actual displacement")
plt.axhline(reference, linestyle="--",
            label="Reference")
plt.xlabel("Time (s)")
plt.ylabel("Displacement (m)")
plt.title("PID closed-loop response")
plt.legend()
plt.grid()
plt.show()

# Tracking error
plt.figure()
plt.plot(t, error)
plt.xlabel("Time (s)")
plt.ylabel("Error (m)")
plt.title("Tracking error")
plt.grid()
plt.show()

# Control force
plt.figure()
plt.plot(t, u)
plt.xlabel("Time (s)")
plt.ylabel("Force (N)")
plt.title("Controller effort")
plt.grid()
plt.show()

