"""Import Math and Pygame libraries"""
import math
import pygame

pygame.init()

SCREEN_WIDTH = 900
SCREEN_HEIGHT = 900
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("My Pygame Window")


def draw_hexagon(centre, radius):
    """Function to draw hexagon"""
    pygame.draw.polygon(screen, (0, 150, 255), [
        (
            centre[0] + radius * math.cos(math.radians(60 * i)),
            centre[1] + radius * math.sin(math.radians(60 * i))
        )
        for i in range(6)
    ], width = 1)


def fill_screen(radius):
    """Function to fill display with hexagons"""

    horizontal_spacing = radius * 1.5
    vertical_spacing = radius * math.sqrt(3)

    row_length = math.ceil((SCREEN_WIDTH - 2 * radius) / horizontal_spacing)
    row_num = math.ceil((SCREEN_HEIGHT - math.sqrt(3) * radius) / vertical_spacing)

    for h in range(row_num):
        for l in range(row_length):

            x = l * horizontal_spacing + radius
            y = h * vertical_spacing + radius

            if l % 2 == 1:
                y += vertical_spacing / 2

            centre = [x, y]

            draw_hexagon(centre, radius)


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((0, 0, 0))

    fill_screen(10)
    
    pygame.display.flip()

pygame.quit()