import time
import json
import os
import pandas as pd

from config import *
from environment import Environment
from metrics import Metrics

from controllers import (
    pd_controller,
    fuzzy_controller,
    mpc_controller,
    mlp_controller
)


# Vieno eksperimento vykdymas
def run_experiment(method, controller, case, seed=None):

    env = Environment()
    metrics = Metrics()

    env.reset(
        scenario=case["scenario"],
        phase=case["phase"],
        speed=case["speed"],
        seed=case["seed"]
    )

    start_experiment = time.perf_counter()

    for step in range(round(DURATION / DT)):

        # Sprendimo trukmės matavimas
        start = time.perf_counter()

        action = controller(env)

        delay_ms = (time.perf_counter() - start) * 1000

        # Simuliacija ir statistika
        env.step(action)
        metrics.update(env, delay_ms)

    experiment_time = time.perf_counter() - start_experiment

    # Bandymo rezultatai
    result = {
        "method": method,
        "version": "baseline",
        "scenario": case["scenario"],
        "test_case_id": case["test_case_id"],
        "training_seed": seed,
        "acceleration_limits": env.acceleration_limits,
        "speed_limits": env.speed_limits,
        "evaluation_time_seconds": experiment_time
    }

    result.update(metrics.summary())

    return result


# Visų eksperimentų vykdymas
def evaluate():

    with open("data/validation_cases.json", encoding="utf-8") as file:
        cases = json.load(file)

    controllers = [
        ("PD", pd_controller, None),
        ("Fuzzy", fuzzy_controller, None),
        ("MPC", mpc_controller, None),
        ("MLP", lambda env: mlp_controller(env, 42), 42),
        ("MLP", lambda env: mlp_controller(env, 123), 123)
    ]

    results = []

    total = len(controllers) * len(cases)
    completed = 0

    for method, controller, seed in controllers:

        for case in cases:

            result = run_experiment(
                method, controller, case, seed
            )

            results.append(result)

            completed += 1

            print(
                f"[{completed}/{total}] "
                f"{method} | "
                f"Sėkla: {seed} | "
                f"{case['test_case_id']} | "
                f"RMS: {result['rms_error']:.2f}"
            )

    os.makedirs("results", exist_ok=True)

    df = pd.DataFrame(results)

    df.to_csv(
        "results/validation_results.csv",
        index=False
    )

    print("\nVisi derinimo eksperimentai baigti!")
    print("Rezultatų skaičius:", len(df))


if __name__ == "__main__":
    evaluate()