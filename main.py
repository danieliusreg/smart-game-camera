import pygame
from config import *
from environment import Environment
from controllers import pd_controller, fuzzy_controller, mpc_controller

pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Išmani žaidimo kamera")

clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 20)

env = Environment()

# Valdymo metodai
controllers = {
    "PD": pd_controller,
    "Fuzzy": fuzzy_controller,
    "MPC": mpc_controller
}

selected_method = "PD"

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
                env.reset()
                paused = False

            elif event.key == pygame.K_2:
                selected_method = "Fuzzy"
                env.reset()
                paused = False

            elif event.key == pygame.K_3:
                selected_method = "MPC"
                env.reset()
                paused = False

            elif event.key == pygame.K_SPACE:
                paused = not paused

            elif event.key == pygame.K_r:
                env.reset()
                paused = False

            elif event.key == pygame.K_ESCAPE:
                running = False

    # Simuliacijos atnaujinimas
    if not paused and round(env.time / DT) < round(DURATION / DT):
        action = controllers[selected_method](env)
        env.step(action)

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
        env.player_pos.astype(int),
        2
    )

    # Veikėjas
    pygame.draw.circle(
        screen,
        PLAYER_COLOR,
        env.player_pos.astype(int),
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
        f"Būsena: {status}"
    ]

    for i, text in enumerate(texts):
        screen.blit(
            font.render(text, True, WHITE),
            (20, 20 + i * 28)
        )

    # Valdymo instrukcijos
    instructions = "1 - PD | 2 - Fuzzy | 3 - MPC | SPACE - Pauzė | R - Iš naujo | ESC - Išeiti"

    screen.blit(
        font.render(instructions, True, WHITE),
        (20, HEIGHT - 40)
    )

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()