import pygame
import constants
import logger

def main():
    pygame.init()
    VERSION = pygame.version.ver
    print(f"Starting Asteroids with pygame version: {VERSION}")
    from constants import SCREEN_WIDTH
    from constants import SCREEN_HEIGHT
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    from logger import log_state
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    loop = True
    while loop == True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        pygame.Surface.fill(screen, "black")
        pygame.display.flip()


if __name__ == "__main__":
    main()
