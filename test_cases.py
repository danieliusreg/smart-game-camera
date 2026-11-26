import numpy as np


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
    print("Mokymo sąlygos:", len(TRAIN_CASES))
    print("Derinimo sąlygos:", len(VALIDATION_CASES))
    print("Testavimo sąlygos:", len(TEST_CASES))