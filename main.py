import pygame
import time
from metrics import Metrics
from config import *
from environment import Environment
from scenarios import SCENARIOS
from controllers import (
    pd_controller,
    fuzzy_controller,
    mpc_controller,
    mlp_controller,
    mlp_v2_controller
)

pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Išmani žaidimo kamera")

clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 20)

env = Environment()

metrics = Metrics()

# Valdymo metodai
controllers = {
    "PD": pd_controller,
    "Fuzzy": fuzzy_controller,
    "MPC": mpc_controller,
    "MLP": mlp_controller,
    "MLP V2": mlp_v2_controller
}

selected_method = "PD"

selected_scenario = 1

running = True
paused = False

while running:

    # Programos įvykiai
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_1:
                selected_method = "PD"
                env.reset(selected_scenario)
                metrics.reset()
                paused = False

            elif event.key == pygame.K_2:
                selected_method = "Fuzzy"
                env.reset(selected_scenario)
                metrics.reset()
                paused = False

            elif event.key == pygame.K_3:
                selected_method = "MPC"
                env.reset(selected_scenario)
                metrics.reset()
                paused = False

            elif event.key == pygame.K_4:
                selected_method = "MLP"
                env.reset(selected_scenario)
                metrics.reset()
                paused = False  

            elif event.key == pygame.K_5:
                selected_method = "MLP V2"
                env.reset(selected_scenario)
                metrics.reset()
                paused = False  

            elif event.key == pygame.K_F1:
                selected_scenario = 1
                env.reset(selected_scenario)
                metrics.reset()
                paused = False

            elif event.key == pygame.K_F2:
                selected_scenario = 2
                env.reset(selected_scenario)
                metrics.reset()
                paused = False

            elif event.key == pygame.K_F3:
                selected_scenario = 3
                env.reset(selected_scenario)
                metrics.reset()
                paused = False

            elif event.key == pygame.K_SPACE:
                paused = not paused

            elif event.key == pygame.K_r:
                env.reset(selected_scenario)
                metrics.reset()
                paused = False

            elif event.key == pygame.K_ESCAPE:
                running = False

    # Simuliacijos atnaujinimas
    if not paused and round(env.time / DT) < round(DURATION / DT):

        # Valdiklio skaičiavimo trukmė
        start = time.perf_counter()

        action = controllers[selected_method](env)

        delay_ms = (time.perf_counter() - start) * 1000

        # Simuliacijos atnaujinimas
        env.step(action)

        # Rezultatų matavimas
        metrics.update(env, delay_ms)

    # Fonas
    screen.fill(BACKGROUND)

    # Aplinkos tinklelis
    for x in range(0, WIDTH, 50):
        pygame.draw.line(screen, GRID_COLOR, (x, 0), (x, HEIGHT))

    for y in range(0, HEIGHT, 50):
        pygame.draw.line(screen, GRID_COLOR, (0, y), (WIDTH, y))

    # Kameros kadras
    camera_rect = pygame.Rect(
        env.camera_pos[0] - CAMERA_WIDTH / 2,
        env.camera_pos[1] - CAMERA_HEIGHT / 2,
        CAMERA_WIDTH,
        CAMERA_HEIGHT
    )

    pygame.draw.rect(screen, CAMERA_COLOR, camera_rect, 3)

    # Geltona sekimo paklaidos linija
    pygame.draw.line(
        screen,
        (255, 200, 70),
        env.camera_pos.astype(int),
        env.true_player_pos.astype(int),
        2
    )

    # Veikėjas
    pygame.draw.circle(
        screen,
        PLAYER_COLOR,
        env.true_player_pos.astype(int),
        PLAYER_RADIUS
    )

    # Kameros centras
    pygame.draw.circle(
        screen,
        CAMERA_COLOR,
        env.camera_pos.astype(int),
        4
    )

    # Simuliacijos būsena
    if round(env.time / DT) >= round(DURATION / DT):
        status = "Bandymas baigtas"
    elif paused:
        status = "Sustabdyta"
    else:
        status = "Vykdoma"

    # Informacinis tekstas
    texts = [
        "Išmani žaidimo kamera",
        f"Metodas: {selected_method}",
        f"Laikas: {env.time:.2f} / {DURATION} s",
        f"Būsena: {status}",
        f"Scenarijus: {SCENARIOS[selected_scenario]}",
    ]

    for i, text in enumerate(texts):
        screen.blit(
            font.render(text, True, WHITE),
            (20, 20 + i * 28)
        )

    # Rezultatų rodymas
    stats = metrics.summary()

    statistics = [
        f"RMS paklaida: {stats['rms_error']:.2f} px",
        f"Laikas už kadro: {stats['outside_percent']:.2f} %",
        f"RMS komandos pokytis: {stats['rms_action_change']:.2f}",
        f"Sprendimo delsa: {stats['mean_delay_ms']:.3f} ms",
        f"Pagreičio ribotuvas: {env.acceleration_limits}",
        f"Greičio ribotuvas: {env.speed_limits}",
        f"Ribų pažeidimai: {stats['violation_count']}"
    ]

    for i, text in enumerate(statistics):
        screen.blit(
            font.render(text, True, WHITE),
            (WIDTH - 350, 20 + i * 28)
        )

    # Valdymo instrukcijos
    instructions = "1 - PD | 2 - Fuzzy | 3 - MPC | 4 - MLP V1 | 5 - MLP V2 | SPACE - Pauzė | R - Iš naujo | ESC - Išeiti"

    screen.blit(
        font.render(instructions, True, WHITE),
        (20, HEIGHT - 65)
    )

    scenario_instructions = "F1 - Įprastas | F2 - Staigūs posūkiai | F3 - Greitis ir triukšmas"

    screen.blit(
        font.render(scenario_instructions, True, WHITE),
        (20, HEIGHT - 35)
    )

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()