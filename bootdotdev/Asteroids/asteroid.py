import pygame
import random

import constants
from circleshape import CircleShape
from logger import log_event

class Asteroid(CircleShape):

    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
        self.shape_offsets = []
        num_points = 12
        for i in range(num_points):
            angle = i * (360 / num_points)
            dist = self.radius * random.uniform(0.8, 1.2)
            self.shape_offsets.append(pygame.Vector2(0, 1).rotate(angle) * dist)

    def draw(self, screen) -> None:
        points = [self.position + offset for offset in self.shape_offsets]
        pygame.draw.polygon(screen, "white", points, constants.LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt
        self.wrap_around_screen()

    def split(self) -> None:
        self.kill()
        if self.radius <= constants.ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")

        new_astro_angle = random.uniform(20,50)
        rotated_pos = self.velocity.rotate(new_astro_angle)
        rotated_neg = self.velocity.rotate(-new_astro_angle)
        new_astro_radius = self.radius - constants.ASTEROID_MIN_RADIUS

        pos_astro = Asteroid(self.position.x, self.position.y, new_astro_radius)
        pos_astro.velocity = rotated_pos * 1.2
        neg_astro = Asteroid(self.position.x, self.position.y, new_astro_radius)
        neg_astro.velocity = rotated_neg * 1.2
