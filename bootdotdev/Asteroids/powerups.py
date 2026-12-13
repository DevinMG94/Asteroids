import pygame
import random

import constants
from circleshape import CircleShape


class PowerUP(CircleShape):

    def __init__(self, x: float, y:float) -> None:
        super().__init__(x, y, constants.POWERUP_RADIUS)
        self.kind = random.choice(["rapid_fire", "shield", "invulnerability", "bomb"])
        self.position = pygame.Vector2(constants.SCREEN_WIDTH / 2, constants.SCREEN_HEIGHT / 2)
        self.lifetime = 15

    def draw(self, screen) -> None:
        if self.kind == "rapid_fire":
            colour = "purple"
        elif self.kind == "shield":
            colour = "blue"
        elif self.kind == "invulnerability":
            colour = "yellow"
        elif self.kind == "bomb":
            colour = "red"
        pygame.draw.circle(screen, colour, self.position, self.radius, constants.LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.lifetime -= dt
        if self.lifetime <= 0:
            self.kill()
