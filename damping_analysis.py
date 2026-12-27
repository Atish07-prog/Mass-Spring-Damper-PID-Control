import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
from pathlib import Path

m, k, F = 1, 10, 10
t = np.linspace(0, 15, 1501)
Path('results').mkdir(exist_ok=True)
for c in [0, 1, 3, 2*np.sqrt(m*k), 10]:
    def system(t, state):
        x, v = state
        return [v, (F-c*v-k*x)/m]
    sol = solve_ivp(system, (0, 15), [0, 0], t_eval=t, rtol=1e-8, atol=1e-10)
    plt.plot(t, sol.y[0], label=f'c={c:.2f}, zeta={c/(2*np.sqrt(m*k)):.2f}')
plt.axhline(F/k, linestyle='--', label='Equilibrium')
plt.xlabel('Time (s)'); plt.ylabel('Displacement (m)')
plt.title('Effect of damping'); plt.legend(); plt.grid(); plt.tight_layout()
plt.savefig('results/damping_comparison.png', dpi=200)
plt.show()
