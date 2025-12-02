import serial, time
from mpc.mpc import mpc_random_shooting
import numpy as np

ser = serial.Serial('/dev/ttyACM0', 115200, timeout=0.1)
params = {'m_p':0.1,'m_c':1.0,'l':0.5,'b':0.1}

def read_state_from_serial():
    line = ser.readline().decode().strip()
    if not line:
        return None
    try:
        parts = line.split(',')
        enc = int(parts[0])
        t = int(parts[1])
        # convert encoder to angle/position
        # TODO: convert using wheel radius / CPR
        return np.array([0.0, 0.0, 0.1, 0.0])  # placeholder
    except:
        return None

try:
    while True:
        t0 = time.time()
        s = read_state_from_serial()
        if s is None:
            time.sleep(0.001); continue
        u = mpc_random_shooting(...)  # build by plugging model + s
        pwm = int(np.clip(u/10*255, -255, 255))
        ser.write(f"{pwm}\n".encode())
        # timing to maintain 50 Hz
        dt = time.time() - t0
        time.sleep(max(0, 0.02 - dt))
finally:
    ser.close()
