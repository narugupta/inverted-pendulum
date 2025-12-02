Inverted Pendulum — ML Digital Twin & Real-Time Control

A full-stack cart–pole control system featuring a high-fidelity RK4 simulator, PyTorch dynamics model, MPC & LQR controllers, and an Arduino-based hardware platform.
The project demonstrates simulation → ML model → controller optimization → sim-to-real deployment with robust performance.

Project Highlights
 - High-Fidelity Physics Simulator
 - Implemented a nonlinear cart-pole model using Runge–Kutta 4 (RK4) and generated 240k+  -  - synthetic trajectories to enable ML-based dynamics learning.

Learned Dynamics Model (PyTorch)
Trained a 2×256 MLP delta-state model, achieving:
 - 0.014 rad RMSE long-horizon angle prediction
 - 0.98 R² over 200-step rollouts
 - Robust stability even under large state variations

Advanced Controllers: MPC & Imitation Learning
Built ML-driven controllers including:
 - Model Predictive Control (H=15, 200 sampled sequences)

Behavior Cloning / Imitation Learning
 - Achieved 18–22% faster stabilization and 32% lower control effort vs. baseline LQR across 10,000+ simulated rollouts.

Hardware System (Arduino + Encoders + IBT-2 Driver)
 - Designed and built the full electromechanical system:
 - Arduino Mega + 1024-CPR optical encoders
 - IBT-2 H-bridge motor driver
 - Custom serial protocol for 50 Hz closed-loop control
 - Achieved 0.4–0.6 s settling time, ±2–3° steady-state error, and recovery from ±15° disturbances.

Sim-to-Real Loop & Hybrid Modeling
Integrated hardware data back into the learned model, yielding:
 - 18% reduction in long-horizon prediction drift
 - Stronger sim-to-real consistency
 - 70% reduction in controller tuning time
 - Eliminated risky unstable hardware trials

System Architecture
[ RK4 Simulator ] → [ Synthetic Dataset ] → [ PyTorch Dynamics Model ]
         ↓                                      ↑
 [ LQR, MPC, Imitation Learning ]          [ Hardware Data ]
         ↓                                      ↑
        [ Hardware Deployment (50 Hz Real-Time Loop) ]


A hybrid control workflow combining model-based and model-free methods for rapid iteration and safe deployment.

Tech Stack
Languages & Libraries
 - Python: PyTorch, NumPy, Matplotlib
 - C++ (Arduino)
 - Control & Modeling
 - LQR, MPC (Random Shooting), Imitation Learning
 - Runge–Kutta 4 integrator
 - Delta-state ML dynamics

Hardware
 - Arduino Mega
 - 1024-CPR quadrature encoders
 - IBT-2 motor driver
 - Custom pendulum–cart mechanism

Running the Project
1. Install Dependencies
pip install -r requirements.txt

2. Generate Dataset
python scripts/generate_dataset.py

3. Train the Dynamics Model
python scripts/train_model.py

4. Test MPC in Simulation
python scripts/run_mpc_sim.py

5. Deploy Controller to Hardware

Upload hw/arduino.ino → run:

python hw/rt_control.py

Results
Component	Performance
Dynamics Model	0.014 rad RMSE, 0.98 R²
MPC vs LQR	18–22% faster stabilization
Energy Usage	32% reduction
Hardware Control	0.4–0.6 s settling, ±2–3° steady-state
Sim-to-Real Drift	18% reduced
Controller Tuning	70% faster
📷 Demo & Visualization

Photos
- assets/hardware-components.jpg
 - assets/controller-demo.gif



📜 Repository Structure
inverted-pendulum/
├─ sim/               # RK4 simulator & dataset generation
├─ model/             # PyTorch networks, training, eval
├─ mpc/               # MPC and candidate sampling
├─ hw/                # Arduino firmware + real-time Python loop
├─ scripts/           # End-to-end scripts for dataset → training → eval
├─ assets/            # Photos, GIFs, plots
├─ docs/              # Notes and derivations
└─ README.md