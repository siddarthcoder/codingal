import pygame
import random

pygame.init()

SCREEN_WIDTH, SCREEN_HEIGHT = 500, 500

display_surface = pygame.display.set_mode(
    (SCREEN_WIDTH, SCREEN_HEIGHT)
)

pygame.display.set_caption("car traffic light")

clock = pygame.time.Clock()

background_image = pygame.transform.scale(
    pygame.image.load("lib/python3.9/site-packages/pygame/siddarth/_camera.cpython-39-darwin.so.jpg").convert(),
    (SCREEN_WIDTH, SCREEN_HEIGHT)
)

car_image = pygame.image.load("lib/python3.9/site-packages/pygame/siddarth/porsche gt3 rs.png")

car_image = pygame.transform.scale(
    car_image, (150, 100)
)

CAR_WIDTH = 150
CAR_HEIGHT = 100

RED = (255, 0, 0)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)
YELLOW = (255, 255, 0)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREY = (100, 100, 100)

car_colours = [RED, BLUE, GREEN, YELLOW]

car_x = 50
car_y = 350

car_dx = 3
car_dy = 2

traffic_colours = [RED, YELLOW, GREEN]

traffic_index = 0

font = pygame.font.Font(None, 25)


def change_boundary():

    global traffic_index

    traffic_index = (traffic_index + 1) % 3


def draw_traffic_light():

    pygame.draw.rect(
        display_surface, BLACK, (430, 150, 15, 170)
    )

    pygame.draw.rect(
        display_surface, GREY, (410, 100, 55, 140)
    )

    pygame.draw.circle(
        display_surface, RED if traffic_index == 0 else BLACK,
        (437, 125), 13
    )

    pygame.draw.circle(
        display_surface, YELLOW if traffic_index == 1 else BLACK,
        (437, 170), 13
    )

    pygame.draw.circle(
        display_surface, GREEN if traffic_index == 2 else BLACK,
        (437, 215), 13
    )


def game_loop():

    global car_x, car_y
    global car_dx, car_dy

    running = True

    while running:

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

        car_x += car_dx
        car_y += car_dy

        if car_x <= 0 or car_x >= SCREEN_WIDTH - CAR_WIDTH:

            car_dx = -car_dx
            change_boundary()

        if car_y <= 25 or car_y >= SCREEN_HEIGHT - CAR_HEIGHT:

            car_dy = -car_dy
            change_boundary()

        display_surface.blit(background_image, (0, 0))

        display_surface.blit(car_image, (car_x, car_y))

        draw_traffic_light()

        text = font.render(
            "Automatic Car Movement", True, WHITE
        )

        display_surface.blit(text, (10, 10))

        pygame.display.flip()

        clock.tick(60)

    pygame.quit()


