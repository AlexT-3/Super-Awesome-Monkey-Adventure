import pygame
import sys

pygame.init()
pygame.mixer.init()

WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600

screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Super Epic Monkey Adventure")

clock = pygame.time.Clock()

# Sounds
death_sound = pygame.mixer.Sound("ouch.mp3")
win_sound = pygame.mixer.Sound("yay.mp3")

# Background
background_image = pygame.image.load("park.jpg").convert()
background_image = pygame.transform.scale(background_image, (WINDOW_WIDTH, WINDOW_HEIGHT))

# Load and scale monkey sprite
image_surface = pygame.image.load("monkeyy.png").convert_alpha()
image_surface = pygame.transform.scale(image_surface, (100, 100))

# Create left/right versions
monkey_left = image_surface
monkey_right = pygame.transform.flip(image_surface, True, False)
current_monkey = monkey_right

# Start coordinates
start_x = 100
start_y = 300

# Display timers
kill_message_time = 0
win_message_time = 0

# Player
player_rect = pygame.Rect(start_x, start_y, 100, 90)
player_speed = 5

velocity_y = 0
gravity = 0.5
jump_strength = -10
on_ground = False

show_kill_message = False

# Lava
lavas = [
    pygame.Rect(350, 550, 120, 50)
]

# Floor
floor_rect = pygame.Rect(0, 550, 800, 50)

# Platforms
platforms = [
    pygame.Rect(200, 450, 120, 20),
    pygame.Rect(400, 380, 120, 20),
    pygame.Rect(600, 320, 120, 20),
    pygame.Rect(100, 300, 120, 20),
    pygame.Rect(350, 250, 120, 20)
]

# Coins
coins = [
    pygame.Rect(250, 420, 20, 20),
    pygame.Rect(450, 350, 20, 20),
    pygame.Rect(650, 290, 20, 20),
    pygame.Rect(150, 270, 20, 20),
    pygame.Rect(400, 220, 20, 20)
]

coin_color = (255, 215, 0)

font = pygame.font.SysFont(None, 72)
win_text = font.render("YOU WIN!", True, (0, 0, 0))
kill_text = font.render("YEEEWOUCH!", True, (0, 0, 0))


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

    # Movement + sprite direction
    if keys[pygame.K_LEFT]:
        player_rect.x -= player_speed
        current_monkey = monkey_left

    if keys[pygame.K_RIGHT]:
        player_rect.x += player_speed
        current_monkey = monkey_right

    # Jump
    if keys[pygame.K_SPACE] and on_ground:
        velocity_y = jump_strength
        on_ground = False

    # Gravity
    velocity_y += gravity
    player_rect.y += velocity_y

    # Reset ground state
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

    # Collect coins
    for coin in coins[:]:
        if player_rect.colliderect(coin):
            coins.remove(coin)

    # Win condition
    if len(coins) == 0 and win_message_time == 0:
        win_sound.play()
        win_message_time = pygame.time.get_ticks()

    # Draw background
    screen.blit(background_image, (0, 0))

    # Draw floor
    pygame.draw.rect(screen, (50, 200, 50), floor_rect)

    # Draw platforms
    for platform in platforms:
        pygame.draw.rect(screen, (120, 80, 40), platform)

    # Draw lava
    for lava in lavas:
        pygame.draw.rect(screen, (200, 80, 0), lava)

    # Draw coins
    for coin in coins:
        pygame.draw.ellipse(screen, coin_color, coin)

    # Draw player sprite
    screen.blit(current_monkey, player_rect)

    current_time = pygame.time.get_ticks()

    # Kill message timer
    if show_kill_message:
        if current_time - kill_message_time < 1500:
            screen.blit(kill_text, (250, 250))
        else:
            show_kill_message = False

    # Win message timer
    if win_message_time != 0:
        if current_time - win_message_time < 1500:
            screen.blit(win_text, (250, 250))

    pygame.display.flip()
    clock.tick(60)