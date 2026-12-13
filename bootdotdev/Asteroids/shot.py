import pygame

import constants
from circleshape import CircleShape

class Shot(CircleShape):

    def __init__(self, x: float, y:float):
        super().__init__(x, y, constants.SHOT_RADIUS)

    def draw(self, screen) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, constants.LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt


        #self.wrap_around_screen()
        #use either above for wrapping OR below, not both
        if (self.position.x < 0 or self.position.x > constants.SCREEN_WIDTH or
            self.position.y < 0 or self.position.y > constants.SCREEN_HEIGHT):
            self.kill()
