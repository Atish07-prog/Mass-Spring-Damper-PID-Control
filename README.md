# Mass-Spring-Damper System: Dynamic Modelling and PID Control

A Python-based simulation project exploring the dynamic behaviour, mathematical modelling and feedback control of a second-order mass-spring-damper system.

The project covers open-loop simulation, transfer function analysis, PID controller design, disturbance rejection and robustness analysis under parameter uncertainty.

## Objectives

- Develop the mathematical model of a second-order mechanical system.
- Convert second-order differential equations into state-space representation.
- Simulate system dynamics using numerical integration.
- Understand natural frequency, damping ratio and stability.
- Implement and compare P, PI, PD and PID controllers.
- Evaluate transient response and tracking performance.
- Investigate disturbance rejection and parameter uncertainty.

## System Description

The system consists of a mass connected to a fixed support through a spring and a viscous damper.

Its governing equation, obtained using Newton's second law, is:

\[
m\ddot{x}+c\dot{x}+kx=F(t)
\]

Where:

| Parameter | Description | Nominal value |
|---|---|---:|
| \(m\) | Mass | 1 kg |
| \(c\) | Damping coefficient | 1 Ns/m |
| \(k\) | Spring stiffness | 10 N/m |
| \(F(t)\) | External force | 10 N |

The corresponding state-space representation is:

\[
\dot{\mathbf{x}}=A\mathbf{x}+Bu
\]

\[
A=
\begin{bmatrix}
0&1\\
-\frac{k}{m}&-\frac{c}{m}
\end{bmatrix},
\qquad
B=
\begin{bmatrix}
0\\
\frac{1}{m}
\end{bmatrix}
\]

The transfer function is:

\[
G(s)=\frac{X(s)}{F(s)}
=\frac{1}{ms^2+cs+k}
\]

For the nominal parameters:

\[
G(s)=\frac{1}{s^2+s+10}
\]

## Project Structure

```text
Mass-Spring-Damper-PID-Control/
│
├── open_loop.py
├── transfer_function.py
├── pid_controller.py
├── damping_analysis.py
├── controller_comparison.py
├── disturbance_rejection.py
├── robustness_analysis.py
│
├── results/
│   ├── damping_comparison.png
│   ├── pid_comparison.png
│   ├── control_effort.png
│   ├── disturbance_response.png
│   └── robustness_comparison.png
│
├── requirements.txt
├── README.md
└── report.pdf
```

## Implementation

### 1. Open-Loop Dynamic Simulation

- Modelled the mass-spring-damper system using coupled first-order differential equations.
- Numerically solved the equations using `scipy.integrate.solve_ivp`.
- Analysed displacement and velocity responses.
- Studied the effect of damping on system behaviour.

### 2. Transfer Function Analysis

Derived and implemented the transfer function:

\[
G(s)=\frac{1}{s^2+s+10}
\]

Analysed system poles and stability.

### 3. PID Controller Design

Implemented four feedback controller configurations:

- Proportional (P)
- Proportional-Integral (PI)
- Proportional-Derivative (PD)
- Proportional-Integral-Derivative (PID)

The PID control law is:

\[
u(t)=K_pe(t)+K_i\int_0^t e(\tau)d\tau
+K_d\frac{de(t)}{dt}
\]

where \(e(t)\) represents the difference between the reference displacement and actual displacement.

### 4. Disturbance Rejection

Introduced an external force disturbance and investigated the closed-loop system's ability to maintain the desired displacement.

### 5. Robustness Analysis

Investigated how variations in mass and spring stiffness affect controller performance while keeping the controller gains fixed.

## Performance Evaluation

The controllers are evaluated using:

| Metric | Purpose |
|---|---|
| Overshoot | Measures the maximum response beyond the reference |
| Rise time | Measures the speed of initial response |
| Settling time | Measures the time required to remain within a specified error band |
| Steady-state error | Measures final tracking accuracy |
| Integral Squared Error (ISE) | Quantifies cumulative tracking error |
| Control effort | Measures the magnitude of the required control input |

## Technologies Used

- **Python**
- NumPy
- SciPy
- Matplotlib
- Python Control Systems Library

## Installation and Execution

Clone the repository:

```bash
git clone https://github.com/Atish07-prog/Mass-Spring-Damper-PID-Control.git
```

Navigate into the project directory:

```bash
cd Mass-Spring-Damper-PID-Control
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the simulations individually:

```bash
python open_loop.py
python transfer_function.py
python pid_controller.py
python damping_analysis.py
python controller_comparison.py
python disturbance_rejection.py
python robustness_analysis.py
```

Generated plots are saved in the `results/` directory.
