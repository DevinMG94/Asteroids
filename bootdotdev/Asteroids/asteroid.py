import pygame

import circleshape, constants, random
from logger import log_event

class Asteroid(circleshape.CircleShape):

    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, constants.LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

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
