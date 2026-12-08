import numpy as np
from config import *
import joblib

def pd_controller(env):
    kp = 4.0
    kd = 3.0

    # Padėties paklaida
    error = env.player_pos - env.camera_pos

    # Greičių skirtumas
    velocity_error = env.player_vel - env.camera_vel

    # Kameros pagreitis
    action = kp * error + kd * velocity_error

    return action


# Fuzzy priklausomybės funkcijos
def membership(value, limit):
    value = np.clip(value / limit, -1, 1)

    negative = max(0, -value)
    zero = 1 - abs(value)
    positive = max(0, value)

    return np.array([negative, zero, positive])


# Fuzzy valdiklis vienai ašiai
def fuzzy_axis(error, velocity_error):
    error_membership = membership(error, 100)
    velocity_membership = membership(velocity_error, 150)

    # Fuzzy taisyklių lentelė
    rules = np.array([
        [-600, -400,    0],
        [-300,    0,  300],
        [   0,  400,  600]
    ])

    total = 0.0
    weight_sum = 0.0

    for i in range(3):
        for j in range(3):
            weight = min(
                error_membership[i],
                velocity_membership[j]
            )

            total += weight * rules[i, j]
            weight_sum += weight

    return total / weight_sum if weight_sum > 0 else 0


# Fuzzy valdiklis abiem ašims
def fuzzy_controller(env):
    error = env.player_pos - env.camera_pos
    velocity_error = env.player_vel - env.camera_vel

    action_x = fuzzy_axis(error[0], velocity_error[0])
    action_y = fuzzy_axis(error[1], velocity_error[1])

    return np.array([action_x, action_y])


def mpc_controller(env):

    # Galimos pagreičio reikšmės
    values = [-600, -300, 0, 300, 600]

    best_cost = float("inf")
    best_action = np.zeros(2)

    # Išbandomos visos komandų kombinacijos
    for ax in values:
        for ay in values:

            action = np.array([ax, ay], dtype=float)

            # Pagreičio ribojimas
            acceleration = np.linalg.norm(action)

            if acceleration > MAX_CAMERA_ACCELERATION:
                action *= MAX_CAMERA_ACCELERATION / acceleration

            # Nukopijuojama dabartinė būsena
            camera_pos = env.camera_pos.copy()
            camera_vel = env.camera_vel.copy()
            player_pos = env.player_pos.copy()

            cost = 0.0

            # Būsimo judėjimo prognozavimas
            for i in range(MPC_HORIZON):

                player_pos += env.player_vel * DT

                camera_vel += action * DT

                speed = np.linalg.norm(camera_vel)

                if speed > MAX_CAMERA_SPEED:
                    camera_vel *= MAX_CAMERA_SPEED / speed

                camera_pos += camera_vel * DT

                # Prognozuojama sekimo paklaida
                error = player_pos - camera_pos

                cost += MPC_ERROR_WEIGHT * np.sum(error ** 2)

            # Nuobauda už staigų komandos pasikeitimą
            action_change = action - env.previous_action

            cost += MPC_SMOOTHNESS_WEIGHT * np.sum(action_change ** 2)

            # Geriausios komandos pasirinkimas
            if cost < best_cost:
                best_cost = cost
                best_action = action.copy()

    return best_action


# Išmokytų MLP modelių užkrovimas
mlp_models = {
    42: joblib.load("models/mlp_seed_42.joblib"),
    123: joblib.load("models/mlp_seed_123.joblib")
}


# MLP valdiklis
def mlp_controller(env, seed=42):

    # Padėties paklaida
    error = env.player_pos - env.camera_pos

    # Greičių skirtumas
    velocity_error = env.player_vel - env.camera_vel

    # Neuroninio tinklo įvestys
    features = np.concatenate([
        error,
        velocity_error,
        env.previous_action
    ])

    # Išmokyto modelio pasirinkimas
    model = mlp_models[seed]

    # Pagreičio prognozavimas
    action = model.predict([features])[0]

    return action * MAX_CAMERA_ACCELERATION

# Patobulintų MLP modelių užkrovimas
mlp_v2_models = {
    42: joblib.load("models/mlp_v2_seed_42.joblib"),
    123: joblib.load("models/mlp_v2_seed_123.joblib")
}


# Patobulintas MLP valdiklis
def mlp_v2_controller(env, seed=42):

    error = env.player_pos - env.camera_pos

    velocity_error = env.player_vel - env.camera_vel

    features = np.concatenate([
        error,
        velocity_error,
        env.previous_action
    ])

    model = mlp_v2_models[seed]

    action = model.predict([features])[0]

    return action * MAX_CAMERA_ACCELERATION