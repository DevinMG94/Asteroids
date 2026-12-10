import pygame

import circleshape
import constants
from shot import Shot

class Player(circleshape.CircleShape):

    def __init__(self, x: float, y:float) -> None:
        super().__init__(x, y, constants.PLAYER_RADIUS)
        #self.position: pygame.Vector2 = pygame.Vector2(x, y)
        #self.velocity = pygame.Vector2(0, 0)
        #self.radius = radius
        self.rotation = 0.0

    def draw(self, screen) -> None:
        pygame.draw.polygon(screen, "white", self.triangle(), constants.LINE_WIDTH)

    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    def rotate(self, dt: float) -> None:
        self.rotation += constants.PLAYER_TURN_SPEED * dt

    def move(self, dt: float) -> None:
        unit_vector = pygame.Vector2(0,1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * constants.PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector

    def shoot(self) -> None:
        new_shot = Shot(self.position.x, self.position.y)

        new_shot.velocity = pygame.Vector2(0,1)
        new_shot.velocity = new_shot.velocity.rotate(self.rotation)
        new_shot.velocity *= constants.PLAYER_SHOOT_SPEED

        #unit_vector = pygame.Vector2(0,1)
        #rotated_vector = unit_vector.rotate(self.rotation)
        #rotated_with_speed_vector = rotated_vector * constants.PLAYER_SHOOT_SPEED * dt
        #new_shot += rotated_with_speed_vector

    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_SPACE]:
            self.shoot()
