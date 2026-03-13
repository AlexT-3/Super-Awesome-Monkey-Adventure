import pygame
import sys

pygame.init()
pygame.mixer.init()

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
LEVEL_WIDTH = 2000   # level is much wider

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Super Epic Monkey Adventure")

clock = pygame.time.Clock()

# Sounds
death_sound = pygame.mixer.Sound("ouch.mp3")
win_sound = pygame.mixer.Sound("yay.mp3")

# Background
background = pygame.image.load("park.jpg").convert()
background = pygame.transform.scale(background, (LEVEL_WIDTH, SCREEN_HEIGHT))

# Monkey sprite
image_surface = pygame.image.load("monkeyy.png").convert_alpha()
image_surface = pygame.transform.scale(image_surface, (100, 100))

monkey_left = image_surface
monkey_right = pygame.transform.flip(image_surface, True, False)
current_monkey = monkey_right

# Start
start_x = 100
start_y = 300

player_rect = pygame.Rect(start_x, start_y, 100, 90)

player_speed = 5
velocity_y = 0
gravity = 0.5
jump_strength = -10
on_ground = False

camera_x = 0

# Floor
floor_rect = pygame.Rect(0, 550, LEVEL_WIDTH, 50)

# Platforms
platforms = [
    pygame.Rect(300, 450, 120, 20),
    pygame.Rect(600, 380, 120, 20),
    pygame.Rect(900, 320, 120, 20),
    pygame.Rect(1200, 300, 120, 20),
    pygame.Rect(1500, 250, 120, 20)
]

# Lava
lavas = [
    pygame.Rect(700, 550, 200, 50),
    pygame.Rect(1400, 550, 200, 50)
]

# Coins
coins = [
    pygame.Rect(350, 420, 20, 20),
    pygame.Rect(650, 350, 20, 20),
    pygame.Rect(950, 290, 20, 20),
    pygame.Rect(1250, 270, 20, 20),
    pygame.Rect(1600, 220, 20, 20)
]

font = pygame.font.SysFont(None, 72)
win_text = font.render("YOU WIN!", True, (0,0,0))
kill_text = font.render("YEEEWOUCH!", True, (0,0,0))

kill_message_time = 0
win_message_time = 0
show_kill_message = False


def reset_player():
    global velocity_y, show_kill_message, kill_message_time

    player_rect.x = start_x
    player_rect.y = start_y
    velocity_y = 0

    death_sound.play()

    show_kill_message = True
    kill_message_time = pygame.time.get_ticks()


while True:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        player_rect.x -= player_speed
        current_monkey = monkey_left

    if keys[pygame.K_RIGHT]:
        player_rect.x += player_speed
        current_monkey = monkey_right

    if keys[pygame.K_SPACE] and on_ground:
        velocity_y = jump_strength
        on_ground = False

    # Gravity
    velocity_y += gravity
    player_rect.y += velocity_y

    on_ground = False

    # Lava collision
    for lava in lavas:
        if player_rect.colliderect(lava):
            reset_player()

    # Floor collision
    if player_rect.colliderect(floor_rect) and velocity_y >= 0:
        player_rect.bottom = floor_rect.top
        velocity_y = 0
        on_ground = True

    # Platform collision
    for platform in platforms:
        if player_rect.colliderect(platform) and velocity_y >= 0:
            if player_rect.bottom <= platform.top + 10:
                player_rect.bottom = platform.top
                velocity_y = 0
                on_ground = True

    # Coin collection
    for coin in coins[:]:
        if player_rect.colliderect(coin):
            coins.remove(coin)

    if len(coins) == 0 and win_message_time == 0:
        win_sound.play()
        win_message_time = pygame.time.get_ticks()

    # CAMERA (follow player)
    camera_x = player_rect.centerx - SCREEN_WIDTH // 2

    # Keep camera inside level
    camera_x = max(0, min(camera_x, LEVEL_WIDTH - SCREEN_WIDTH))

    # DRAWING
    screen.blit(background, (-camera_x, 0))

    pygame.draw.rect(screen, (50,200,50),
                     (floor_rect.x - camera_x, floor_rect.y,
                      floor_rect.width, floor_rect.height))

    for platform in platforms:
        pygame.draw.rect(screen, (120,80,40),
                         (platform.x - camera_x, platform.y,
                          platform.width, platform.height))

    for lava in lavas:
        pygame.draw.rect(screen, (200,80,0),
                         (lava.x - camera_x, lava.y,
                          lava.width, lava.height))

    for coin in coins:
        pygame.draw.ellipse(screen, (255,215,0),
                            (coin.x - camera_x, coin.y,
                             coin.width, coin.height))

    screen.blit(current_monkey,
                (player_rect.x - camera_x, player_rect.y))

    current_time = pygame.time.get_ticks()

    if show_kill_message:
        if current_time - kill_message_time < 1500:
            screen.blit(kill_text, (250,250))
        else:
            show_kill_message = False

    if win_message_time != 0:
        if current_time - win_message_time < 1500:
            screen.blit(win_text, (250,250))

    pygame.display.flip()
    clock.tick(60)