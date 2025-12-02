# sim/dynamics.py
import numpy as np

g = 9.81

def cartpole_continuous(state, u, params):
    # state: [x, x_dot, theta, theta_dot]
    x, x_dot, th, th_dot = state
    m = params['m_p']   # pendulum mass
    M = params['m_c']   # cart mass
    l = params['l']     # pendulum length (to center of mass)
    b = params.get('b', 0.1)  # friction/damping
    I = params.get('I', 0.0)  # pendulum inertia around COM (optional)

    # Equations of motion (standard cart-pole)
    sin = np.sin(th); cos = np.cos(th)
    total_mass = M + m
    denom = total_mass - m * cos**2

    th_ddot = (g * sin + cos * ( -u - m * l * th_dot**2 * sin + b * x_dot)/total_mass ) / (l * (4/3 - m * cos**2 / total_mass))
    x_ddot  = (u + m * l * (th_dot**2 * sin - th_ddot * cos) - b * x_dot) / total_mass
    return np.array([x_dot, x_ddot, th_dot, th_ddot])

def rk4_step(state, u, dt, params):
    k1 = cartpole_continuous(state, u, params)
    k2 = cartpole_continuous(state + 0.5*dt*k1, u, params)
    k3 = cartpole_continuous(state + 0.5*dt*k2, u, params)
    k4 = cartpole_continuous(state + dt*k3, u, params)
    return state + dt*(k1 + 2*k2 + 2*k3 + k4)/6.0
