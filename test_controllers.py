import numpy as np
from environment import Environment
from controllers import pd_controller, fuzzy_controller, mpc_controller
from config import *

env = Environment()

# 1. Rankinio skaičiavimo patikra
action = pd_controller(env)

assert np.allclose(action, [450, 0])
print("1. Rankinio skaičiavimo patikra: OK")

# 2. Nulinės paklaidos patikra
env.player_pos = env.camera_pos.copy()
env.player_vel = env.camera_vel.copy()

action = pd_controller(env)

assert np.allclose(action, [0, 0])
print("2. Nulinės paklaidos patikra: OK")

# 3. Greičio ir pagreičio ribų patikra
env.reset()

for i in range(1200):
    action = pd_controller(env)
    env.step(action)

    assert np.linalg.norm(env.camera_vel) <= MAX_CAMERA_SPEED + 0.000001
    assert np.linalg.norm(env.previous_action) <= MAX_CAMERA_ACCELERATION + 0.000001

print("3. Greičio ir pagreičio ribų patikra: OK")

print("Visos patikros sėkmingos!")


# 4. Fuzzy nulinės paklaidos patikra
env.reset()

env.player_pos = env.camera_pos.copy()
env.player_vel = env.camera_vel.copy()

action = fuzzy_controller(env)

assert np.allclose(action, [0, 0])
print("4. Fuzzy nulinės paklaidos patikra: OK")

# 5. Fuzzy judėjimo krypties patikra
env.player_pos = env.camera_pos + np.array([100, 0])

action = fuzzy_controller(env)

assert np.allclose(action, [400, 0])
print("5. Fuzzy judėjimo krypties patikra: OK")

# 6. Fuzzy greičio ir pagreičio ribų patikra
env.reset()

for i in range(1200):
    action = fuzzy_controller(env)
    env.step(action)

    assert np.linalg.norm(env.camera_vel) <= MAX_CAMERA_SPEED + 0.000001
    assert np.linalg.norm(env.previous_action) <= MAX_CAMERA_ACCELERATION + 0.000001

print("6. Fuzzy greičio ir pagreičio ribų patikra: OK")

print("Visos PD ir Fuzzy patikros sėkmingos!")


# 7. MPC nulinės paklaidos patikra
env.reset()

env.player_pos = env.camera_pos.copy()
env.player_vel = env.camera_vel.copy()

action = mpc_controller(env)

assert np.allclose(action, [0, 0])
print("7. MPC nulinės paklaidos patikra: OK")

# 8. MPC judėjimo krypties patikra
env.reset()

env.player_pos = env.camera_pos + np.array([100, 0])
env.player_vel = np.zeros(2)

action = mpc_controller(env)

assert action[0] > 0
assert np.isclose(action[1], 0)
print("8. MPC judėjimo krypties patikra: OK")

# 9. MPC prognozė nekeičia tikros būsenos
env.reset()

old_player_pos = env.player_pos.copy()
old_player_vel = env.player_vel.copy()
old_camera_pos = env.camera_pos.copy()
old_camera_vel = env.camera_vel.copy()
old_action = env.previous_action.copy()
old_time = env.time

action = mpc_controller(env)

assert np.allclose(env.player_pos, old_player_pos)
assert np.allclose(env.player_vel, old_player_vel)
assert np.allclose(env.camera_pos, old_camera_pos)
assert np.allclose(env.camera_vel, old_camera_vel)
assert np.allclose(env.previous_action, old_action)
assert env.time == old_time

print("9. MPC būsenos patikra: OK")

# 10. MPC greičio ir pagreičio ribų patikra
env.reset()

for i in range(1200):
    action = mpc_controller(env)
    env.step(action)

    assert np.linalg.norm(env.camera_vel) <= MAX_CAMERA_SPEED + 0.000001
    assert np.linalg.norm(env.previous_action) <= MAX_CAMERA_ACCELERATION + 0.000001

print("10. MPC greičio ir pagreičio ribų patikra: OK")

print("Visos PD, Fuzzy ir MPC patikros sėkmingos!")