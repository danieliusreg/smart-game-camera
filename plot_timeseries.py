import os
import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from config import *
from environment import Environment

from controllers import (
    pd_controller,
    fuzzy_controller,
    mpc_controller,
    mlp_controller,
    mlp_v2_controller
)


# Pasirinkto bandymo sąlygos
with open("data/test_cases.json", encoding="utf-8") as file:
    cases = json.load(file)

case = next(
    case for case in cases
    if case["test_case_id"] == "test_3_9"
)


controllers = {
    "PD": pd_controller,
    "Fuzzy": fuzzy_controller,
    "MPC": mpc_controller,
    "MLP V1 (42)": lambda env: mlp_controller(env, 42),
    "MLP V1 (123)": lambda env: mlp_controller(env, 123),
    "MLP V2 (42)": lambda env: mlp_v2_controller(env, 42),
    "MLP V2 (123)": lambda env: mlp_v2_controller(env, 123)
}

results = []

# Eksperimentų vykdymas
for name, controller in controllers.items():

    env = Environment()

    env.reset(
        scenario=case["scenario"],
        phase=case["phase"],
        speed=case["speed"],
        seed=case["seed"]
    )

    last_action = np.zeros(2)

    for step in range(round(DURATION / DT)):

        action = controller(env)

        env.step(action)

        error = env.true_player_pos - env.camera_pos

        action_change = np.linalg.norm(
            env.previous_action - last_action
        )

        outside = (
            abs(error[0]) + PLAYER_RADIUS > CAMERA_WIDTH / 2
            or
            abs(error[1]) + PLAYER_RADIUS > CAMERA_HEIGHT / 2
        )

        results.append({
            "method": name,
            "test_case_id": case["test_case_id"],
            "time": env.time,
            "tracking_error": np.linalg.norm(error),
            "action_change": action_change,
            "outside": outside,
            "player_x": env.true_player_pos[0],
            "player_y": env.true_player_pos[1],
            "camera_x": env.camera_pos[0],
            "camera_y": env.camera_pos[1],
            "action_x": env.previous_action[0],
            "action_y": env.previous_action[1]
        })

        last_action = env.previous_action.copy()

    print(f"{name}: bandymas baigtas")
# Rezultatų išsaugojimas
os.makedirs("results/graphs", exist_ok=True)

df = pd.DataFrame(results)

df.to_csv(
    "results/timeseries.csv",
    index=False
)

# Sekimo paklaidos grafikas
plt.figure(figsize=(12, 6))

for name in controllers:

    data = df[df["method"] == name]

    plt.plot(
        data["time"],
        data["tracking_error"],
        label=name,
        linewidth=1.5
    )

plt.title("Sekimo paklaida bandymo metu – test_3_9")
plt.xlabel("Laikas (s)")
plt.ylabel("Sekimo paklaida (px)")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig(
    "results/graphs/06_tracking_timeseries.png",
    dpi=300
)

plt.close()

# MLP valdymo komandų palyginimas
plt.figure(figsize=(12, 6))

for name in controllers:

    if not name.startswith("MLP"):
        continue

    data = df[df["method"] == name]

    plt.plot(
        data["time"],
        data["action_change"],
        label=name,
        linewidth=1
    )

plt.title("MLP komandų pokyčiai bandymo metu – test_3_9")
plt.xlabel("Laikas (s)")
plt.ylabel("Komandos pokytis (px/s²)")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig(
    "results/graphs/07_action_timeseries.png",
    dpi=300
)

plt.close()

print("\nLaiko eilučių duomenys išsaugoti!")
print("Duomenų eilučių skaičius:", len(df))
print("Sugeneruoti 2 grafikai!")