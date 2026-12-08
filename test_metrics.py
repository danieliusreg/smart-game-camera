import numpy as np
from environment import Environment
from metrics import Metrics
from config import *

env = Environment()
metrics = Metrics()

# 1. RMS sekimo paklaidos patikra
env.camera_pos = np.array([400.0, 300.0])
env.true_player_pos = np.array([430.0, 340.0])

metrics.update(env, 2.0)

assert np.isclose(metrics.summary()["rms_error"], 50)
print("1. RMS sekimo paklaidos patikra: OK")

# 2. Laiko už kadro patikra
metrics.reset()

env.true_player_pos = env.camera_pos.copy()
metrics.update(env, 2.0)

env.true_player_pos = env.camera_pos + np.array([300.0, 0.0])
metrics.update(env, 2.0)

assert np.isclose(metrics.summary()["outside_percent"], 50)
print("2. Laiko už kadro patikra: OK")

# 3. Komandos pokyčio patikra
metrics.reset()

env.previous_action = np.array([30.0, 40.0])
metrics.update(env, 2.0)

assert np.isclose(metrics.summary()["rms_action_change"], 50)
print("3. Komandos pokyčio patikra: OK")

# 4. Sprendimo delsos patikra
metrics.reset()

metrics.update(env, 2.0)
metrics.update(env, 4.0)

assert np.isclose(metrics.summary()["mean_delay_ms"], 3)
print("4. Sprendimo delsos patikra: OK")

# 5. Ribų pažeidimo patikra
metrics.reset()

env.camera_vel = np.array([MAX_CAMERA_SPEED + 10, 0.0])
metrics.update(env, 1.0)

assert metrics.summary()["violation_count"] == 1
assert not metrics.summary()["success"]

print("5. Ribų pažeidimo patikra: OK")

# 6. Sėkmingo bandymo patikra
metrics.reset()
env.reset()

metrics.update(env, 1.0)

assert metrics.summary()["success"]
print("6. Bandymo sėkmės patikra: OK")

# 7. Statistikos išvalymo patikra
metrics.reset()

assert metrics.steps == 0
assert metrics.summary()["rms_error"] == 0
assert metrics.summary()["outside_percent"] == 0
assert metrics.summary()["rms_action_change"] == 0
assert metrics.summary()["mean_delay_ms"] == 0
assert metrics.summary()["violation_count"] == 0
assert not metrics.summary()["success"]

print("7. Statistikos išvalymo patikra: OK")

print("\nVisos statistikos patikros sėkmingos!")