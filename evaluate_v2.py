import json
import os
import pandas as pd

from evaluate import run_experiment
from controllers import mlp_v2_controller


if __name__ == "__main__":

    with open("data/validation_cases.json", encoding="utf-8") as file:
        cases = json.load(file)

    results = []

    total = len(cases) * 2
    completed = 0

    for seed in [42, 123]:

        for case in cases:

            result = run_experiment(
                "MLP",
                lambda env: mlp_v2_controller(env, seed),
                case,
                seed
            )

            result["version"] = "v2"

            results.append(result)

            completed += 1

            print(
                f"[{completed}/{total}] "
                f"MLP V2 | "
                f"Sėkla: {seed} | "
                f"{case['test_case_id']} | "
                f"RMS: {result['rms_error']:.2f}"
            )

    os.makedirs("results", exist_ok=True)

    pd.DataFrame(results).to_csv(
        "results/validation_results_v2.csv",
        index=False
    )

    print("\nVisi MLP V2 derinimo eksperimentai baigti!")
    print("Rezultatų skaičius:", len(results))