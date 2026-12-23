import math
import random
import pygame

screen_width = 800
screen_height = 500
player_start_x = 370
player_start_y = 380
enemy_start_y_min = 50
enemy_start_y_max = 150
enemy_speed_x = 4
enemy_speed_y = 40
bullet_speed_y = 10
collision_distance = 27

pygame.init()
screen = pygame.display.set_mode((screen_width, screen_height))
background = pygame.image.load("lib/python3.9/site-packages/pygame/siddarth/a-visually-striking-space-nebula-with-a-reddish-pink-hue-contrasted-against-a-field-of-stars-cosmic-elegance-and-ethereal-beauty-defined-free-photo.jpg")
pygame.display.set_caption("Space Invaders")
icon = pygame.image.load("lib/python3.9/site-packages/pygame/siddarth/5-2-star-wars-ship-vector-png.png")
pygame.display.set_icon(icon)

playerimg = pygame.image.load("lib/python3.9/site-packages/pygame/siddarth/33ebc2c2a8ca24a8e96f269fdc352e38.jpg")
playerx = player_start_x
playery = player_start_y
playerx_change = 0

enemyimg = []
enemyx = []
enemyy = []
enemyx_change = []
enemyy_change = []
num_of_enemies = 6

for i in range(num_of_enemies):
    enemyimg.append(pygame.image.load("lib/python3.9/site-packages/pygame/siddarth/ship3.png"))
    enemyx.append(random.randint(0, screen_width - 64))
    enemyy.append(random.randint(enemy_start_y_min, enemy_start_y_max))
    enemyx_change.append(enemy_speed_x)
    enemyy_change.append(enemy_speed_y)

bulletimg = pygame.image.load("lib/python3.9/site-packages/pygame/siddarth/images.jpeg")
bulletx = 0
bullety = player_start_y
bullet_state = "ready"
score_value = 0
font = pygame.font.Font("freesansbold.ttf", 32)
text_x = 10
text_y = 10
over_font = pygame.font.Font("freesansbold.ttf", 64)


def show_score(x, y):
    score = font.render("score :" + str(score_value), True, (255, 255, 255))
    screen.blit(score, (x, y))


def game_over_text():
    over_text = over_font.render("game over", True, (255, 255, 255))
    screen.blit(over_text, (200, 250))


def player(x, y):
    screen.blit(playerimg, (x, y))


def enemy(index, x, y):
    screen.blit(enemyimg[index], (x, y))


def fire_bullet(x, y):
    global bullet_state
    bullet_state = "fire"
    screen.blit(bulletimg, (x + 16, y + 10))


def iscollision(enemyx, enemyy, bulletx, bullety):
    distance = math.sqrt((enemyx - bulletx) ** 2 + (enemyy - bullety) ** 2)
    return distance < collision_distance


running = True
while running:
    screen.fill((0, 0, 0))
    screen.blit(background, (0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                playerx_change = -5
            if event.key == pygame.K_RIGHT:
                playerx_change = 5
            if event.key == pygame.K_SPACE and bullet_state == "ready":
                bulletx = playerx
                bullety = player_start_y
        if event.type == pygame.KEYUP:
            if event.key in (pygame.K_LEFT, pygame.K_RIGHT):
                playerx_change = 0

    playerx += playerx_change
    playerx = max(0, min(playerx, screen_width - 64))

    game_over = False
    for i in range(num_of_enemies):
        if enemyy[i] > 340:
            game_over = True
            break

        enemyx[i] += enemyx_change[i]

        if enemyx[i] <= 0 or enemyx[i] >= screen_width - 64:
            enemyx_change[i] *= -1
            enemyy[i] += enemyy_change[i]

        if iscollision(enemyx[i], enemyy[i], bulletx, bullety):
            bullety = player_start_y
            bullet_state = "ready"
            score_value += 1
            enemyx[i] = random.randint(0, screen_width - 64)
            enemyy[i] = random.randint(enemy_start_y_min, enemy_start_y_max)

        enemy(i, enemyx[i], enemyy[i])

    if game_over:
        game_over_text()
    else:
        if bullet_state == "fire":
            fire_bullet(bulletx, bullety)
            bullety -= bullet_speed_y
            if bullety <= 0:
                bullety = player_start_y
                bullet_state = "ready"

    player(playerx, playery)
    show_score(text_x, text_y)
    pygame.display.update()

pygame.quit()