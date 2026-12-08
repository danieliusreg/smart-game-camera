import os
import time
import joblib
import numpy as np
import pandas as pd

from sklearn.neural_network import MLPRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline

from train import generate_training_data
from config import *


# Mokymo duomenų papildymas triukšmu
def add_noise(X):

    rng = np.random.default_rng(2026)

    X_noisy = X.copy()

    # Padėties paklaidos triukšmas
    X_noisy[:, 0:2] += rng.normal(
        0, 5, size=(len(X), 2)
    )

    # Greičio paklaidos triukšmas
    X_noisy[:, 2:4] += rng.normal(
        0, 10, size=(len(X), 2)
    )

    return X_noisy


# Patobulinto modelio mokymas
def train_model_v2(X, y, seed):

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

    start_time = time.perf_counter()

    model.fit(X, y / MAX_CAMERA_ACCELERATION)

    training_time = time.perf_counter() - start_time

    os.makedirs("models", exist_ok=True)
    os.makedirs("results", exist_ok=True)

    # V2 modelio išsaugojimas
    joblib.dump(
        model,
        f"models/mlp_v2_seed_{seed}.joblib"
    )

    mlp = model.named_steps["mlp"]

    # Mokymo kreivė
    losses = pd.DataFrame({
        "epoch": range(1, len(mlp.loss_curve_) + 1),
        "loss": mlp.loss_curve_
    })

    losses.to_csv(
        f"results/mlp_v2_loss_seed_{seed}.csv",
        index=False
    )

    print(f"\nMLP V2 su sėkla {seed} išmokytas!")
    print(f"Mokymo trukmė: {training_time:.2f} s")
    print(f"Epochų skaičius: {mlp.n_iter_}")
    print(f"Mokymo paklaida: {mlp.loss_:.6f}")

    return {
        "version": "v2",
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

    X_noisy = add_noise(X)

    print("Mokymo duomenys paruošti!")
    print("Įvesties forma:", X_noisy.shape)
    print("Išvesties forma:", y.shape)

    training_results = []

    for seed in [42, 123]:

        result = train_model_v2(X_noisy, y, seed)
        training_results.append(result)

    pd.DataFrame(training_results).to_csv(
        "results/training_summary_v2.csv",
        index=False
    )

    print("\nAbu MLP V2 modeliai išmokyti!")