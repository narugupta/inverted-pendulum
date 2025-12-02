# mpc/mpc.py
import numpy as np
import torch

def mpc_random_shooting(model, s0, H=15, N=200, u_min=-10, u_max=10, device='cpu'):
    # sample N sequences of H controls
    seqs = np.random.uniform(u_min, u_max, size=(N, H))
    s0_rep = np.repeat(s0[None, :], N, axis=0)  # shape (N, state_dim)
    s_pred = torch.tensor(s0_rep, dtype=torch.float32).to(device)

    cost = np.zeros(N)
    model.eval()
    with torch.no_grad():
        for t in range(H):
            u_t = torch.tensor(seqs[:,t].reshape(N,1), dtype=torch.float32).to(device)
            d_pred = model(s_pred, u_t)            # (N, state_dim)
            s_pred = s_pred + d_pred
            # cost: angle^2 + 0.01*control^2 + position penalty
            theta = s_pred[:,2].cpu().numpy()
            cost += theta**2 + 0.01*(seqs[:,t]**2)
    idx = np.argmin(cost)
    # return first control of best sequence
    return float(seqs[idx,0])
