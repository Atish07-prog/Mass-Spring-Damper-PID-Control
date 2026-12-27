import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp, trapezoid
from pathlib import Path

m, c, k, reference = 1, 1, 10, 1
t = np.linspace(0, 15, 1501)
Path('results').mkdir(exist_ok=True)
controllers = {'P': (30,0,0), 'PI': (30,20,0), 'PD': (30,0,10), 'PID': (30,20,10)}
fig, ax = plt.subplots()
fig2, ax2 = plt.subplots()
print('Controller | Overshoot (%) | Final error (m) | Settling (s) | ISE | Effort')
for name, (Kp, Ki, Kd) in controllers.items():
    def system(t, state):
        x, v, I = state
        e = reference-x
        u = Kp*e+Ki*I-Kd*v
        return [v, (u-c*v-k*x)/m, e]
    sol = solve_ivp(system, (0,15), [0,0,0], t_eval=t, rtol=1e-8, atol=1e-10)
    x,v,I = sol.y
    e = reference-x
    u = Kp*e+Ki*I-Kd*v
    outside = np.flatnonzero(abs(e)>0.02*reference)
    settling = 'not reached' if len(outside) and outside[-1]==len(t)-1 else f'{t[outside[-1]+1]:.2f}' if len(outside) else '0'
    print(f'{name:4} | {max(0,(max(x)-reference)/reference*100):.2f} | {abs(e[-1]):.5f} | {settling} | {trapezoid(e**2,t):.3f} | {trapezoid(u**2,t):.3f}')
    ax.plot(t,x,label=name); ax2.plot(t,u,label=name)
ax.axhline(reference,linestyle='--',label='Reference')
for a, f, ylabel, title, filename in [(ax,fig,'Displacement (m)','Controller comparison','pid_comparison'),(ax2,fig2,'Force (N)','Control effort','control_effort')]:
    a.set(xlabel='Time (s)',ylabel=ylabel,title=title); a.legend(); a.grid(); f.tight_layout(); f.savefig(f'results/{filename}.png',dpi=200)
plt.show()