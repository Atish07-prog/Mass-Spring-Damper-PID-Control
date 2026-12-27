#Mass-Spring-Damper System with PID Control
Objective
Study numerical modelling, feedback control and sensitivity to disturbances and parameter changes in a linear mechanical system.
Model
mx'' + cx' + k*x = u + d

Nominal parameters: m=1 kg, c=1 Ns/m, k=10 N/m. Reference displacement: 1 m. Nominal PID gains: Kp=30, Ki=20, Kd=10.
Setup
Run pip install -r requirements.txt.
Experiments
Run open_loop.py, transfer_function.py and pid_controller.py, then damping_analysis.py, controller_comparison.py, disturbance_rejection.py and robustness_analysis.py. The last four scripts save figures in results/ relative to the working directory.
Results
Add your measured metrics, plots and interpretation after running the experiments. Compare reference tracking, final error, settling time, integral squared error and control effort. Explain the influence of each PID term.
Limitations
Ideal linear plant, perfect state measurements, unlimited actuator force, continuous-time feedback. Finite simulation results do not establish general robust stability. Gains are illustrative, not optimized.
Reference
Feedback Systems, Astrom and Murray: https://fbsbook.org/
