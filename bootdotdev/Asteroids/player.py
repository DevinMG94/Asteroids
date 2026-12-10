import circleshape, constants, pygame

class Player(circleshape.CircleShape):

    def __init__(self, x: float, y:float) -> None:
        super().__init__(x, y, constants.PLAYER_RADIUS)
        #self.position: pygame.Vector2 = pygame.Vector2(x, y)
        #self.velocity = pygame.Vector2(0, 0)
        #self.radius = radius
        self.rotation = 0.0
#####################################-Draws Ship-########################################
    def draw(self, screen) -> None:
        pygame.draw.polygon(screen, "white", self.triangle(), constants.LINE_WIDTH)
#####################################-Positions ship-####################################
    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
#####################################-Defines rotation-####################################
    def rotate(self, dt: float) -> None:
        self.rotation += constants.PLAYER_TURN_SPEED * dt

#####################################-Defines movement-####################################
    def move(self, dt: float) -> None:
        unit_vector = pygame.Vector2(0,1) #initialises downward facing; new vector
        rotated_vector = unit_vector.rotate(self.rotation) #updates to where it's facing
        rotated_with_speed_vector = rotated_vector * constants.PLAYER_SPEED * dt #displacement
        self.position += rotated_with_speed_vector #updates position

###############################-Updatess rotation and movement-##############################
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
