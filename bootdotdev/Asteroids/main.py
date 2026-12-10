import pygame, constants, player
from player import Player
from logger import log_state
from asteroid import Asteroid
from asteroidfield import AsteroidField


def main():
    #print(f"Starting Asteroids with pygame version {pygame.version.ver}")
    #print(f"Screen width: {constants.SCREEN_WIDTH}")
    #print(f"Screen height: {constants.SCREEN_HEIGHT}")

    pygame.init()   #initialising pygame
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))     #screen variable
    clock = pygame.time.Clock()     #clock variable

    asteroids = pygame.sprite.Group()
    updatable = pygame.sprite.Group()       #holds all objects that can be updated
    drawable = pygame.sprite.Group()        #holds all objects that can be drown
    AsteroidField.containers = updatable
    Asteroid.containers = (asteroids, updatable, drawable)
    Player.containers = (updatable, drawable)
    player = Player(constants.SCREEN_WIDTH / 2, constants.SCREEN_HEIGHT / 2)        #instantiates the player variable, at centre of screen - imported from player (player.Player)
    asteroid_field = AsteroidField()
    dt = 0.0        #delta time = fps / 1000 ms

    #Infinite Game loop
    while True:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        updatable.update(dt)
        #player.update(dt)       #updates player position with each iteration - obsolete due to above line

        screen.fill("black")        #fills background

        for object in drawable:
            object.draw(screen)

        # player.draw(screen)         #draws player on screen -> obsolete due to above


        pygame.display.flip()       #must be called at end of while loop
        dt = clock.tick(60) / 1000      #.tick() method returns the amount of time that has passed since the last time it was called
        #limits fps to 60


if __name__ == "__main__":
    main()
