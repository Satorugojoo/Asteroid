import pygame
import sys
from player import Player
from logger import log_state,log_event
from asteroid import Asteroid
from constants import SCREEN_WIDTH,SCREEN_HEIGHT
from AsteroidField import AsteroidField
from Shot import Shot

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
    Time = pygame.time.Clock()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Player.containers = (updatable,drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Shot.containers = (shots,updatable,drawable)
    player = Player(SCREEN_WIDTH /2,SCREEN_HEIGHT/2)
    Field = AsteroidField()
    dt = 0
    while (True):
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            pass

        screen.fill("black")

        for object in updatable:
            object.update(dt)

        for asteroid in asteroids:
            if asteroid.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()


        for object in drawable:
            object.draw(screen)

        pygame.display.flip()
        Time.tick(60)
        dt = Time.tick(60) / 1000




if __name__ == "__main__":
    main()
