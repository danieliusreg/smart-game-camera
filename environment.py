import numpy as np
from config import *


class Environment:
    def __init__(self):
        self.reset()

    def reset(self):
        # Veikėjo padėtis ir greitis
        self.player_pos = np.array([400.0, 300.0])
        self.player_vel = np.array([PLAYER_SPEED, 0.0])

        # Kameros padėtis ir greitis
        self.camera_pos = np.array([400.0, 300.0])
        self.camera_vel = np.zeros(2)

        # Ankstesnė valdymo komanda
        self.previous_action = np.zeros(2)

        self.time = 0.0

    def step(self, action):
        # Kameros pagreičio ribojimas
        acceleration = np.linalg.norm(action)

        if acceleration > MAX_CAMERA_ACCELERATION:
            action = action * MAX_CAMERA_ACCELERATION / acceleration

        # Kameros greičio atnaujinimas
        self.camera_vel += action * DT

        # Kameros greičio ribojimas
        speed = np.linalg.norm(self.camera_vel)

        if speed > MAX_CAMERA_SPEED:
            self.camera_vel *= MAX_CAMERA_SPEED / speed

        # Kameros judėjimas
        self.camera_pos += self.camera_vel * DT

        # Veikėjo judėjimas
        self.player_pos += self.player_vel * DT

        # Veikėjo krypties pakeitimas
        if self.player_pos[0] <= 150 or self.player_pos[0] >= WIDTH - 150:
            self.player_vel[0] *= -1

        # Išsaugoma valdymo komanda
        self.previous_action = action.copy()

        # Simuliacijos laikas
        self.time += DT