import pygame, constants, player
from player import Player
from logger import log_state


def main():
    #print(f"Starting Asteroids with pygame version {pygame.version.ver}")
    #print(f"Screen width: {constants.SCREEN_WIDTH}")
    #print(f"Screen height: {constants.SCREEN_HEIGHT}")

    pygame.init()
    #initialising pygame
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
    #screen variable
    clock = pygame.time.Clock()
    #clock variable
    player = Player(constants.SCREEN_WIDTH / 2, constants.SCREEN_HEIGHT / 2)
    #instantiates the player variable, at centre of screen - imported from player (player.Player)
    dt = 0.0
    #delta time = fps / 1000 ms





    #Game loop
    while True:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        player.update(dt)
        #updates player position with each iteration
        screen.fill("black")
        #fills background
        player.draw(screen)
        #draws player on screen
        pygame.display.flip()
        #must be called at end of while loop
        dt = clock.tick(60) / 1000
        #.tick() method returns the amount of time that has passed since the last time it was called



if __name__ == "__main__":
    main()
