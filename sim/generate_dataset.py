from sim.dataset import generate_dataset
params = {'m_p':0.1,'m_c':1.0,'l':0.5,'b':0.1}

S, U, dS = generate_dataset(
    n_traj=1000,
    steps=200,
    dt=0.02,
    params=params
)

import numpy as np
np.save("S.npy", S)
np.save("U.npy", U)
np.save("dS.npy", dS)

print("Dataset saved.")
