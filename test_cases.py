import numpy as np
import json
import os


def generate_cases(split, seed, count, scenarios):
    rng = np.random.default_rng(seed)

    cases = []

    for scenario in scenarios:
        for i in range(count):

            case = {
                "test_case_id": f"{split}_{scenario}_{i + 1}",
                "scenario": scenario,
                "phase": float(rng.uniform(0, 6)),
                "speed": float(rng.uniform(0.8, 1.2)),
                "seed": int(rng.integers(0, 1000000))
            }

            cases.append(case)

    return cases


# Mokymo sąlygos
TRAIN_CASES = generate_cases(
    "train", 100, 30, [1, 2]
)

# Derinimo sąlygos
VALIDATION_CASES = generate_cases(
    "validation", 200, 10, [1, 2, 3]
)

# Galutinio testavimo sąlygos
TEST_CASES = generate_cases(
    "test", 300, 10, [1, 2, 3]
)


if __name__ == "__main__":

    os.makedirs("data", exist_ok=True)

    datasets = {
        "train": TRAIN_CASES,
        "validation": VALIDATION_CASES,
        "test": TEST_CASES
    }

    for name, cases in datasets.items():

        with open(f"data/{name}_cases.json", "w", encoding="utf-8") as file:
            json.dump(cases, file, indent=4)

        print(f"{name}: išsaugota {len(cases)} sąlygų")