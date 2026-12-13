import pygame
import random

import constants
from circleshape import CircleShape

class Particle(CircleShape):

    def __init__(self, x: float, y: float) -> None:
        super().__init__(x, y, constants.PARTICLE_RADIUS)
        self.lifetime = constants.PARTICLE_LIFE_TIME
        angle = random.uniform(0, 360)
        speed = random.uniform(50, 150)
        self.velocity = pygame.Vector2(0,1).rotate(angle) * speed

    def draw(self, screen) -> None:
        pygame.draw.circle(screen, "orange", self.position, self.radius, constants.PARTICLE_LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt
        self.lifetime -= dt
        if self.lifetime <= 0:
            self.kill()
