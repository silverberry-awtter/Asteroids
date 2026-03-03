import pygame
import sys
from constants import *
import logger
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from logger import log_event
from shot import Shot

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
    clock = pygame.time.Clock()

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()


    Player.containers = (updatable, drawable)

    Asteroid.containers = (asteroids, updatable, drawable)

    AsteroidField.containers = (updatable)

    Shot.containers = (shots, updatable, drawable)

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)  # Put player in the center of Screen
    asteroid_field = AsteroidField()

    dt = 0.0
    loop = True
    while loop == True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
     #   player.update(dt)
        for obj in updatable:
            obj.update(dt)

    #    Collision Detection
        for asteroid in asteroids:
            if asteroid.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.split()





        pygame.Surface.fill(screen, "black")


     #   player.draw(screen)  #Draw the Player
        for obj in drawable:
            obj.draw(screen)

     #       drawable.draw(screen)

        pygame.display.flip()
        dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()
