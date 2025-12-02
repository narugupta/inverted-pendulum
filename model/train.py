# model/train.py
import torch, torch.optim as optim
from torch.utils.data import TensorDataset, DataLoader
from model.net import DynamicsMLP

def train(S, U, dS, device='cpu', epochs=20, batch=512, lr=1e-3):
    S_t = torch.tensor(S, dtype=torch.float32).to(device)
    U_t = torch.tensor(U, dtype=torch.float32).to(device)
    dS_t = torch.tensor(dS, dtype=torch.float32).to(device)

    ds = TensorDataset(S_t, U_t, dS_t)
    loader = DataLoader(ds, batch_size=batch, shuffle=True, drop_last=True)

    model = DynamicsMLP().to(device)
    opt = optim.Adam(model.parameters(), lr=lr)
    loss_fn = torch.nn.MSELoss()

    for e in range(epochs):
        total = 0.0
        for s,u,ds_t in loader:
            pred = model(s, u)
            loss = loss_fn(pred, ds_t)
            opt.zero_grad(); loss.backward(); opt.step()
            total += loss.item() * s.size(0)
        print(f"Epoch {e+1}/{epochs} loss = {total/len(loader.dataset):.6f}")
    return model
