import pygame
import numpy as np
import math

pygame.init()

WIDTH, HEIGHT = 1000, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Orbis - Particle Sphere")

clock = pygame.time.Clock()

N = 3000
RADIUS = 180

# Generate particles using Fibonacci sphere
points = []

for i in range(N):
    y = 1 - (2 * (i + 0.5) / N)
    r = math.sqrt(1 - y * y)
    theta = i * 2.399963

    x = math.cos(theta) * r
    z = math.sin(theta) * r

    points.append([x, y, z])

points = np.array(points)

angle = 0
running = True

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((8, 9, 12))

    angle += 0.008

    # Rotation around Y-axis
    cos_a = math.cos(angle)
    sin_a = math.sin(angle)

    for x, y, z in points:

        rx = x * cos_a + z * sin_a
        rz = -x * sin_a + z * cos_a

        # Perspective projection
        perspective = 3.2 / (3.2 - rz)

        px = int(WIDTH / 2 + rx * RADIUS * perspective)
        py = int(HEIGHT / 2 + y * RADIUS * perspective)

        # Brightness based on depth
        brightness = int(80 + 175 * (rz + 1) / 2)

        color = (
            int(brightness * 0.67),
            int(brightness * 0.53),
            brightness
        )

        size = max(1, int(2 * perspective))

        pygame.draw.circle(screen, color, (px, py), size)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()