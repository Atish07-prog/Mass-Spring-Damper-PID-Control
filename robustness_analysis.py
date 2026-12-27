import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp, trapezoid
from pathlib import Path

c,r = 1,1
Kp,Ki,Kd = 30,20,10
t = np.linspace(0,15,1501)
Path('results').mkdir(exist_ok=True)
cases = {'Nominal':(1,10),'Mass +20%':(1.2,10),'Mass -20%':(.8,10),'Stiffness +20%':(1,12),'Stiffness -20%':(1,8)}
for name,(m,k) in cases.items():
    def system(t,state):
        x,v,I = state
        e = r-x
        u = Kp*e+Ki*I-Kd*v
        return [v,(u-c*v-k*x)/m,e]
    sol = solve_ivp(system,(0,15),[0,0,0],t_eval=t,rtol=1e-8,atol=1e-10)
    x = sol.y[0]
    plt.plot(t,x,label=name)
    print(f'{name}: final error={abs(r-x[-1]):.5f} m, ISE={trapezoid((r-x)**2,t):.4f}')
plt.axhline(r,linestyle='--',label='Reference'); plt.xlabel('Time (s)'); plt.ylabel('Displacement (m)'); plt.title('Parameter sensitivity with fixed PID gains'); plt.legend(); plt.grid(); plt.tight_layout(); plt.savefig('results/robustness_comparison.png',dpi=200); plt.show()
