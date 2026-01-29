import pygame
from player import Player
from logger import log_state
from constants import SCREEN_WIDTH,SCREEN_HEIGHT,PLAYER_RADIUS,LINE_WIDTH

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
    Time = pygame.time.Clock()
    player = Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2)
    dt = 0
    while (True):
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            pass
        screen.fill("black")
        player.update(dt)
        player.draw(screen)
        pygame.display.flip()
        Time.tick(60)
        dt = Time.tick(60) / 1000




if __name__ == "__main__":
    main()
