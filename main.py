import pygame
from constants import *
from logger import log_state
from player import Player

def main():
    # Logging
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    # Start pygame and GUI
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # Set up clock
    clock = pygame.time.Clock()
    dt = 0.0
    FPS = 60

    # Groups
    updatable = pygame.sprite.Group()
    drawable =  pygame.sprite.Group()

    Player.containers = (updatable, drawable)

    # Set up player
    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2
    player = Player(x, y)

    # Game loop
    while True:
        log_state()

        for event in pygame.event.get():
            # Check if game has been closed
            if event.type == pygame.QUIT:
                return

            # Game loop logic
            screen.fill("black")
            updatable.update(dt)
            for obj in updatable:
                obj.draw(screen)

            # Update display
            pygame.display.flip()

        dt = clock.tick(FPS) / 1000

if __name__ == "__main__":
    main()
