import pygame
import constants
from pysteroids.player import Player

def main():
    print("Starting Asteroids!")
    print("Screen width: " +  str(constants.SCREEN_WIDTH))
    print("Screen height: " +  str(constants.SCREEN_HEIGHT))
    pygame.init()    
    x = constants.SCREEN_WIDTH / 2
    y = constants.SCREEN_HEIGHT / 2
    player = Player(x, y)  
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill(pygame.Color("black"))
        player.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
