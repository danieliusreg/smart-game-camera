import numpy as np
from environment import Environment
from controllers import pd_controller
from test_cases import TRAIN_CASES
from config import *

import os
import time
import joblib
import pandas as pd

from sklearn.neural_network import MLPRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline


# Neuroninio tinklo įvesties duomenys
def get_features(env):

    error = env.player_pos - env.camera_pos
    velocity_error = env.player_vel - env.camera_vel

    return np.concatenate([
        error,
        velocity_error,
        env.previous_action
    ])


# Mokymo duomenų generavimas
def generate_training_data():

    env = Environment()

    X = []
    y = []

    for case in TRAIN_CASES:

        env.reset(
            scenario=case["scenario"],
            phase=case["phase"],
            speed=case["speed"],
            seed=case["seed"]
        )

        for step in range(round(DURATION / DT)):

            # Dabartinė sistemos būsena
            features = get_features(env)

            # Eksperto valdymo komanda
            action = pd_controller(env)

            # Simuliacijos atnaujinimas
            env.step(action)

            # Duomenų išsaugojimas
            X.append(features)
            y.append(env.previous_action.copy())

    return np.array(X), np.array(y)


def train_model(X, y, seed):

    # Neuroninio tinklo sukūrimas
    model = Pipeline([
        ("scaler", StandardScaler()),

        ("mlp", MLPRegressor(
            hidden_layer_sizes=(32,),
            activation="relu",
            solver="adam",
            max_iter=100,
            random_state=seed
        ))
    ])

    # Mokymo pradžia
    start_time = time.perf_counter()

    # Neuroninio tinklo mokymas
    model.fit(X, y / MAX_CAMERA_ACCELERATION)

    training_time = time.perf_counter() - start_time

    # Modelio išsaugojimas
    os.makedirs("models", exist_ok=True)

    joblib.dump(model, f"models/mlp_seed_{seed}.joblib")

    # Mokymo kreivės išsaugojimas
    os.makedirs("results", exist_ok=True)

    mlp = model.named_steps["mlp"]

    losses = pd.DataFrame({
        "epoch": range(1, len(mlp.loss_curve_) + 1),
        "loss": mlp.loss_curve_
    })

    losses.to_csv(
        f"results/mlp_loss_seed_{seed}.csv",
        index=False
    )

    print(f"\nModelis su sėkla {seed} išmokytas!")
    print(f"Mokymo trukmė: {training_time:.2f} s")
    print(f"Epochų skaičius: {mlp.n_iter_}")
    print(f"Galutinė mokymo paklaida: {mlp.loss_:.6f}")

    return {
        "training_seed": seed,
        "training_time_seconds": training_time,
        "training_samples": len(X),
        "epochs": mlp.n_iter_,
        "max_epochs": 100,
        "loss": mlp.loss_,
        "model_parameters": 290
    }



if __name__ == "__main__":

    X, y = generate_training_data()

    print("Mokymo duomenys sugeneruoti!")
    print("Įvesties duomenų forma:", X.shape)
    print("Išvesties duomenų forma:", y.shape)

    training_results = []

    for seed in [42, 123]:
        result = train_model(X, y, seed)
        training_results.append(result)

    pd.DataFrame(training_results).to_csv(
        "results/training_summary.csv",
        index=False
    )

    print("\nAbu modeliai išmokyti!")