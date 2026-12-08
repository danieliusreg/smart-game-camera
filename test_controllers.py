import numpy as np
from environment import Environment
from controllers import (
    pd_controller,
    fuzzy_controller,
    mpc_controller,
    mlp_controller,
    mlp_v2_controller
)
from config import *

env = Environment()

# 1. PD rankinio skaičiavimo patikra
env.reset()

env.player_pos = np.array([400.0, 300.0])
env.camera_pos = np.array([400.0, 300.0])
env.player_vel = np.array([150.0, 0.0])
env.camera_vel = np.zeros(2)

assert np.allclose(pd_controller(env), [450, 0])
print("1. PD rankinio skaičiavimo patikra: OK")

# 2. PD, Fuzzy ir MPC nulinės paklaidos patikra
env.reset()

env.player_pos = env.camera_pos.copy()
env.player_vel = env.camera_vel.copy()

for controller in [pd_controller, fuzzy_controller, mpc_controller]:
    assert np.allclose(controller(env), [0, 0])

print("2. Nulinės paklaidos patikra: OK")

# 3. Judėjimo krypties patikra
env.reset()

env.player_pos = env.camera_pos + np.array([100.0, 0.0])
env.player_vel = np.zeros(2)

assert pd_controller(env)[0] > 0
assert np.allclose(fuzzy_controller(env), [400, 0])
assert mpc_controller(env)[0] > 0

print("3. Judėjimo krypties patikra: OK")

# 4. MPC nekeičia tikrosios būsenos
env.reset()

old_player = env.true_player_pos.copy()
old_observation = env.player_pos.copy()
old_player_vel = env.player_vel.copy()
old_camera = env.camera_pos.copy()
old_velocity = env.camera_vel.copy()
old_action = env.previous_action.copy()
old_time = env.time

mpc_controller(env)

assert np.array_equal(env.true_player_pos, old_player)
assert np.array_equal(env.player_pos, old_observation)
assert np.array_equal(env.player_vel, old_player_vel)
assert np.array_equal(env.camera_pos, old_camera)
assert np.array_equal(env.camera_vel, old_velocity)
assert np.array_equal(env.previous_action, old_action)
assert env.time == old_time

print("4. MPC būsenos patikra: OK")

# 5. Abiejų MLP modelių išvesties patikra
env.reset()

for seed in [42, 123]:
    action = mlp_controller(env, seed)

    assert action.shape == (2,)
    assert np.all(np.isfinite(action))

    print(f"5. MLP sėklos {seed} patikra: OK")

# 6. Visų metodų judėjimo ribų patikra
controllers = {
    "PD": pd_controller,
    "Fuzzy": fuzzy_controller,
    "MPC": mpc_controller,
    "MLP 42": lambda env: mlp_controller(env, 42),
    "MLP 123": lambda env: mlp_controller(env, 123),
    "MLP V2 42": lambda env: mlp_v2_controller(env, 42),
    "MLP V2 123": lambda env: mlp_v2_controller(env, 123)
}

for name, controller in controllers.items():

    for scenario in [1, 2, 3]:
        env.reset(scenario)

        for step in range(120):
            action = controller(env)

            assert np.all(np.isfinite(action))

            env.step(action)

            assert np.linalg.norm(env.camera_vel) <= MAX_CAMERA_SPEED + 1e-6
            assert np.linalg.norm(env.previous_action) <= MAX_CAMERA_ACCELERATION + 1e-6

    print(f"6. {name} judėjimo ribų patikra: OK")

# 7. Stebėjimo triukšmo atkuriamumas
env.reset(scenario=3, seed=42)
observation = env.player_pos.copy()
velocity = env.player_vel.copy()

env.reset(scenario=3, seed=42)

assert np.array_equal(env.player_pos, observation)
assert np.array_equal(env.player_vel, velocity)
assert not np.array_equal(env.player_pos, env.true_player_pos)

print("7. Stebėjimo triukšmo patikra: OK")

print("\nVisos valdiklių patikros sėkmingos!")