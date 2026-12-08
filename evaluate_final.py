import json
import os
import pandas as pd

from evaluate import run_experiment

from controllers import (
    pd_controller,
    fuzzy_controller,
    mpc_controller,
    mlp_controller,
    mlp_v2_controller
)


if __name__ == "__main__":

    with open("data/test_cases.json", encoding="utf-8") as file:
        cases = json.load(file)

    controllers = [
        ("PD", "baseline", pd_controller, None),

        ("Fuzzy", "baseline", fuzzy_controller, None),

        ("MPC", "baseline", mpc_controller, None),

        ("MLP", "baseline",
         lambda env: mlp_controller(env, 42), 42),

        ("MLP", "baseline",
         lambda env: mlp_controller(env, 123), 123),

        ("MLP", "v2",
         lambda env: mlp_v2_controller(env, 42), 42),

        ("MLP", "v2",
         lambda env: mlp_v2_controller(env, 123), 123)
    ]

    results = []

    total = len(controllers) * len(cases)
    completed = 0

    os.makedirs("results", exist_ok=True)

    for method, version, controller, seed in controllers:

        for case in cases:

            result = run_experiment(
                method,
                controller,
                case,
                seed
            )

            result["version"] = version

            results.append(result)

            completed += 1

            print(
                f"[{completed}/{total}] "
                f"{method} | "
                f"{version} | "
                f"Sėkla: {seed} | "
                f"{case['test_case_id']} | "
                f"RMS: {result['rms_error']:.2f}"
            )

            pd.DataFrame(results).to_csv(
                "results/final_results.csv",
                index=False
            )

    print("\nVisi galutiniai eksperimentai baigti!")
    print("Rezultatų skaičius:", len(results))