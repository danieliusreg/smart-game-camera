import numpy as np
from config import *
from scenarios import player_position


class Environment:
    def __init__(self):
        self.reset()

    def reset(self, scenario=1, phase=0.0, speed=1.0, seed=42):

        # Scenarijaus nustatymai
        self.scenario = scenario
        self.phase = phase
        self.speed = speed
        self.rng = np.random.default_rng(seed)

        self.time = 0.0

        # Tikroji veikėjo padėtis ir greitis
        self.true_player_pos = player_position(
            0, scenario, phase, speed
        )

        self.true_player_vel = (
            player_position(DT, scenario, phase, speed)
            - self.true_player_pos
        ) / DT

        # Pradinė kameros būsena
        self.camera_pos = self.true_player_pos.copy()
        self.camera_vel = np.zeros(2)

        self.previous_action = np.zeros(2)

        # Ribotuvų suveikimų skaičius
        self.acceleration_limits = 0
        self.speed_limits = 0

        self.update_observation()

    def update_observation(self):

        # Valdikliams prieinama informacija
        self.player_pos = self.true_player_pos.copy()
        self.player_vel = self.true_player_vel.copy()

        # Trečiame scenarijuje pridedamas triukšmas
        if self.scenario == 3:
            self.player_pos += self.rng.normal(0, 5, 2)
            self.player_vel += self.rng.normal(0, 10, 2)

    def step(self, action):

        # Kameros pagreičio ribojimas
        acceleration = np.linalg.norm(action)

        if acceleration > MAX_CAMERA_ACCELERATION:
            action = action * MAX_CAMERA_ACCELERATION / acceleration
            self.acceleration_limits += 1

        # Kameros greičio atnaujinimas
        self.camera_vel += action * DT

        # Kameros greičio ribojimas
        speed = np.linalg.norm(self.camera_vel)

        if speed > MAX_CAMERA_SPEED:
            self.camera_vel *= MAX_CAMERA_SPEED / speed
            self.speed_limits += 1

        # Kameros judėjimas
        self.camera_pos += self.camera_vel * DT

        # Ankstesnė veikėjo padėtis
        old_position = self.true_player_pos.copy()

        # Laiko atnaujinimas
        self.time += DT

        # Nauja veikėjo padėtis
        self.true_player_pos = player_position(
            self.time,
            self.scenario,
            self.phase,
            self.speed
        )

        # Veikėjo greičio apskaičiavimas
        self.true_player_vel = (
            self.true_player_pos - old_position
        ) / DT

        # Valdymo komandos išsaugojimas
        self.previous_action = action.copy()

        # Stebėjimo duomenų atnaujinimas
        self.update_observation()