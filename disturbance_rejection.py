import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
from pathlib import Path

m,c,k,r = 1,1,10,1
Kp,Ki,Kd = 30,20,10
Path('results').mkdir(exist_ok=True)
fig, ax = plt.subplots()
for disturbance in [0,5]:
    def system(t,state,d):
        x,v,I = state
        e = r-x
        u = Kp*e+Ki*I-Kd*v
        return [v,(u+d-c*v-k*x)/m,e]
    a = solve_ivp(system,(0,5),[0,0,0],args=(0,),t_eval=np.linspace(0,5,501),rtol=1e-8,atol=1e-10)
    b = solve_ivp(system,(5,20),a.y[:,-1],args=(disturbance,),t_eval=np.linspace(5,20,1501),rtol=1e-8,atol=1e-10)
    t = np.concatenate((a.t,b.t[1:]))
    x = np.concatenate((a.y[0],b.y[0,1:]))
    ax.plot(t,x,label=f'Disturbance: {disturbance} N')
    print(f'{disturbance} N: final absolute error = {abs(r-x[-1]):.5f} m')
ax.axhline(r,linestyle='--',label='Reference'); ax.axvline(5,linestyle=':',label='Disturbance starts')
ax.set(xlabel='Time (s)',ylabel='Displacement (m)',title='Disturbance rejection'); ax.legend(); ax.grid(); fig.tight_layout(); fig.savefig('results/disturbance_response.png',dpi=200)
plt.show()
