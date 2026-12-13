import pygame

from circleshape import CircleShape
import constants
from shot import Shot
from powerups import PowerUP

class Player(CircleShape):

    def __init__(self, x: float, y:float) -> None:
        super().__init__(x, y, constants.PLAYER_RADIUS)
        self.rotation = 0.0
        self.shoot_timer = 0
        self.shield = False
        self.invulnerability_timer = 0.0
        self.rapid_fire_timer = 0.0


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

    def shoot(self) -> None:
        if self.shoot_timer > 0:
            return
        cooldown = constants.PLAYER_SHOOT_COOLDOWN_SECONDS
        if self.rapid_fire_timer > 0:
            cooldown /= 3
        self.shoot_timer = cooldown
        new_shot = Shot(self.position.x, self.position.y)
        new_shot.velocity = pygame.Vector2(0,1)
        new_shot.velocity = new_shot.velocity.rotate(self.rotation)
        new_shot.velocity *= constants.PLAYER_SHOOT_SPEED

    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()
        self.shoot_timer -= dt
        self.rapid_fire_timer -= dt
        self.invulnerability_timer -= dt

        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.accelerate(dt)
        if keys[pygame.K_s]:
            self.accelerate(-dt)
        if keys[pygame.K_SPACE]:
            self.shoot()

        self.move(dt)
        self.wrap_around_screen()

    def move(self, dt: float) -> None:
        direction = pygame.Vector2(0,1).rotate(self.rotation)
        self.velocity += direction * constants.PLAYER_ACCELERATION * dt

    def accelerate(self, dt:float) -> None:
        self.velocity *= constants.PLAYER_DRAG ** dt
        if self.velocity.length() > constants.PLAYER_MAX_SPEED:
            self.velocity.scale_to_length(constants.PLAYER_MAX_SPEED)
        self.position += self.velocity * dt

    def activate_powerup(self, kind) -> None:
        if kind == "rapid_fire":
            self.rapid_fire_timer = constants.POWERUP_DURATION
        elif kind == "invulnerability":
            self.invulnerability_timer = constants.POWERUP_DURATION
        elif kind == "shield":
            self.shield = True
