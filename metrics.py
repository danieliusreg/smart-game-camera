import numpy as np
from config import *


class Metrics:

    def __init__(self):
        self.reset()

    def reset(self):
        self.steps = 0
        self.error_sum = 0.0
        self.outside_count = 0
        self.change_sum = 0.0
        self.delay_sum = 0.0
        self.violation_count = 0
        self.last_action = np.zeros(2)

    def update(self, env, delay_ms):

        # Sekimo paklaida
        error = env.true_player_pos - env.camera_pos
        self.error_sum += np.sum(error ** 2)

        # Ar visas veikėjas yra kameros kadre
        if (abs(error[0]) + PLAYER_RADIUS > CAMERA_WIDTH / 2 or
                abs(error[1]) + PLAYER_RADIUS > CAMERA_HEIGHT / 2):
            self.outside_count += 1

        # Valdymo komandos pokytis
        action = env.previous_action
        self.change_sum += np.sum((action - self.last_action) ** 2)
        self.last_action = action.copy()

        # Sprendimo delsa
        self.delay_sum += delay_ms

        # Faktiniai judėjimo ribų pažeidimai
        if (np.linalg.norm(env.camera_vel) > MAX_CAMERA_SPEED + 1e-6 or
                np.linalg.norm(action) > MAX_CAMERA_ACCELERATION + 1e-6):
            self.violation_count += 1

        self.steps += 1

    def summary(self):

        n = max(self.steps, 1)
        outside = 100 * self.outside_count / n

        return {
            "rms_error": float(np.sqrt(self.error_sum / n)),
            "outside_percent": outside,
            "rms_action_change": float(np.sqrt(self.change_sum / n)),
            "mean_delay_ms": self.delay_sum / n,
            "violation_count": self.violation_count,
            "success": (
                self.steps > 0
                and outside <= 5
                and self.violation_count == 0
            )
        }