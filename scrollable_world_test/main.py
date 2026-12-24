import math
import pygame
from World import World

pygame.init()

clock = pygame.time.Clock()

SCREEN_WIDTH = 900
SCREEN_HEIGHT = 900
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("My Pygame Window")

def key_get_pressed():
    key_state = pygame.key.get_pressed()

    return key_state


def draw_hexagon(centre, radius):
    """Function to draw hexagon"""
    pygame.draw.polygon(screen, (0, 150, 255), [
        (
            centre[0] + radius * math.cos(math.radians(60 * i)),
            centre[1] + radius * math.sin(math.radians(60 * i))
        )
        for i in range(6)
    ], width = 1)


def convert_tile_coordinates(tile, radius, offset):
    x = 1.5 * radius * tile.q
    y = math.sqrt(3) * radius * (tile.r + tile.q/2)

    x += offset[0]
    y += offset[1]

    return (x, y)


def draw_world(world, radius, offset):
    for tile in world.tiles.values():
        coords = convert_tile_coordinates(tile, radius, offset)

        if coords[0] + radius < 0 or coords[0] - radius > SCREEN_WIDTH or coords[1] + radius < 0 or coords[1] - radius > SCREEN_HEIGHT:
            continue
        
        draw_hexagon(coords, radius)




generated_world = World(10)
generated_world.generate_world()

camera_offset = [SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2]
camera_speed = 200
base_radius = 50
camera_zoom = 1.0
dragging = False
previous_mouse_pos = pygame.mouse.get_pos()


running = True
while running:

    delta_time = clock.tick() / 1000

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEWHEEL:
            mouse_pos = pygame.mouse.get_pos()
            old_zoom = camera_zoom

            if event.y > 0:
                camera_zoom += 0.1

            elif event.y < 0:
                camera_zoom -= 0.1

            camera_zoom = min(3.0, max(0.2, camera_zoom))

            if camera_zoom != old_zoom:
                camera_offset[0] = mouse_pos[0] - ((mouse_pos[0] - camera_offset[0]) / old_zoom) * camera_zoom
                camera_offset[1] = mouse_pos[1] - ((mouse_pos[1] - camera_offset[1]) / old_zoom) * camera_zoom

        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                dragging = True
                previous_mouse_pos = pygame.mouse.get_pos()

        if event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1:
                dragging = False

    if dragging:
        current_mouse_pos = pygame.mouse.get_pos()

        h_movement = current_mouse_pos[0] - previous_mouse_pos[0]
        v_movement = current_mouse_pos[1] - previous_mouse_pos[1]

        camera_offset[0] += h_movement
        camera_offset[1] += v_movement

        previous_mouse_pos = current_mouse_pos



    key_state = key_get_pressed()

    if key_state[pygame.K_UP]:
        camera_offset[1] += delta_time * camera_speed

    if key_state[pygame.K_DOWN]:
        camera_offset[1] -= delta_time * camera_speed

    if key_state[pygame.K_LEFT]:
        camera_offset[0] += delta_time * camera_speed

    if key_state[pygame.K_RIGHT]:
        camera_offset[0] -= delta_time * camera_speed


    screen.fill((0, 0, 0))

    draw_world(generated_world, round(base_radius * camera_zoom, 1), camera_offset)
    
    pygame.display.flip()

pygame.quit()
