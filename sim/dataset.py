# sim/dataset.py
import numpy as np
from sim.dynamics import rk4_step

def generate_trajectory(init_state, controller, params, dt=0.02, steps=200):
    s = np.array(init_state)
    traj = []
    for _ in range(steps):
        u = controller(s)          # user-specified function, can be noise
        s_next = rk4_step(s, u, dt, params)
        traj.append((s.copy(), u, (s_next - s).copy()))
        s = s_next
    return traj

def random_policy(s):
    return np.random.uniform(-10, 10)  # example force bounds

def generate_dataset(n_traj=1000, steps=200, dt=0.02, params=None):
    data = []
    for _ in range(n_traj):
        # sample initial state e.g. small angle +/- 0.5 rad etc
        init = np.array([0.0, 0.0, np.random.uniform(-0.5, 0.5), np.random.uniform(-0.5, 0.5)])
        traj = generate_trajectory(init, random_policy, params, dt, steps)
        data.extend(traj)
    # convert to arrays
    S = np.stack([t[0] for t in data])
    U = np.stack([t[1] for t in data])[:,None]
    dS = np.stack([t[2] for t in data])
    return S, U, dS
