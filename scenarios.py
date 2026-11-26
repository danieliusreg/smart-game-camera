import numpy as np
from config import *


SCENARIOS = {
    1: "Įprastas judėjimas",
    2: "Staigūs krypties pakeitimai",
    3: "Naujas greitis ir triukšmas"
}


def player_position(time, scenario, phase=0.0, speed=1.0):

    # 1 scenarijus – judėjimas elipse
    if scenario == 1:
        x = WIDTH / 2 + 300 * np.cos(time * 0.5 * speed + phase)
        y = HEIGHT / 2 + 180 * np.sin(time * 0.5 * speed + phase)

    # 2 scenarijus – staigūs posūkiai
    elif scenario == 2:
        t = (time * speed + phase) % 12

        points = [
            [250, 180],
            [850, 180],
            [850, 520],
            [250, 520],
            [250, 180]
        ]

        segment = int(t / 3)
        progress = (t % 3) / 3

        start = np.array(points[segment])
        end = np.array(points[segment + 1])

        return start + (end - start) * progress

    # 3 scenarijus – kintantis greitis
    else:
        angle = time * 0.7 * speed + 0.6 * np.sin(time) + phase

        x = WIDTH / 2 + 320 * np.cos(angle)
        y = HEIGHT / 2 + 200 * np.sin(angle)

    return np.array([x, y], dtype=float)