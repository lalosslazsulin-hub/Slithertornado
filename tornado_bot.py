import math
from collections import deque

import pygame


# Edit these settings to change the bot's appearance and movement.
WIDTH, HEIGHT = 900, 700
BODY_LENGTH = 90
SEGMENT_SPACING = 7
SEGMENT_RADIUS = 9
ORBIT_RADIUS = 190
RADIUS_WAVE = 55
ORBIT_SPEED = 1.4  # radians per second
BACKGROUND = (16, 20, 28)
BODY_COLOR = (70, 220, 130)
HEAD_COLOR = (180, 255, 190)


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Editable Slither-Style Tornado")
    clock = pygame.time.Clock()

    center = pygame.Vector2(WIDTH / 2, HEIGHT / 2)
    history = deque(maxlen=BODY_LENGTH * 5)

    angle = 0.0
    speed = ORBIT_SPEED
    radius = ORBIT_RADIUS
    running = True
    paused = False

    def head_position(a):
        # The slowly changing radius makes the path coil in and out.
        r = radius + RADIUS_WAVE * math.cos(a / 4)
        return center + pygame.Vector2(math.cos(a), math.sin(a)) * r

    head = head_position(angle)
    history.appendleft(head.copy())

    while running:
        dt = min(clock.tick(60) / 1000, 0.05)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    paused = not paused
                elif event.key == pygame.K_UP:
                    radius += 10
                elif event.key == pygame.K_DOWN:
                    radius = max(40, radius - 10)
                elif event.key == pygame.K_RIGHT:
                    speed += 0.1
                elif event.key == pygame.K_LEFT:
                    speed -= 0.1

        if not paused:
            angle += speed * dt
            head = head_position(angle)

            # Keep points along the path so the body follows the head.
            if head.distance_to(history[0]) >= SEGMENT_SPACING:
                history.appendleft(head.copy())

        screen.fill(BACKGROUND)

        # Draw the body using older points from the head's path.
        for i in range(BODY_LENGTH - 1, -1, -1):
            history_index = i
            if history_index < len(history):
                p = history[history_index]
                shade = max(0, 1 - i / BODY_LENGTH)
                color = (
                    int(BODY_COLOR[0] * shade),
                    int(BODY_COLOR[1] * shade),
                    int(BODY_COLOR[2] * shade),
                )
                pygame.draw.circle(
                    screen, color, (round(p.x), round(p.y)), SEGMENT_RADIUS
                )

        pygame.draw.circle(
            screen, HEAD_COLOR, (round(head.x), round(head.y)), SEGMENT_RADIUS + 2
        )

        font = pygame.font.Font(None, 26)
        help_text = "UP/DOWN: orbit radius   LEFT/RIGHT: speed   SPACE: pause"
        screen.blit(font.render(help_text, True, (225, 230, 240)), (18, 18))
        screen.blit(
            font.render(f"Radius: {radius:.0f}   Speed: {speed:.1f}", True, (225, 230, 240)),
            (18, 48),
        )

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
