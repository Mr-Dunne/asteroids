import circleshape
import pygame
import constants
from shot import Shot

class Player(circleshape.CircleShape):
    shots = []

    def __init__(self, x, y):
        super().__init__(x, y, constants.PLAYER_RADIUS)
        self.rotation = 0
        self.shot_timer = 0


    # in the player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def draw(self, screen):
        pygame.draw.polygon(screen, ("purple"), (self.triangle()))

    def update(self, dt):
        self.rotate(dt)
        self.move(dt)
        self.shoot()

    def rotate(self, dt):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a]:
            self.rotation -= constants.PLAYER_TURN_SPEED * dt
        if keys[pygame.K_d]:
            self.rotation += constants.PLAYER_TURN_SPEED * dt

    def move(self, dt):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            forward = pygame.Vector2(0, 1).rotate(self.rotation)
            self.position += forward * constants.PLAYER_SPEED * dt
        if keys[pygame.K_s]:
            forward = pygame.Vector2(0, 1).rotate(self.rotation)
            self.position -= forward * constants.PLAYER_SPEED * dt

    def shoot(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE] and self.shot_timer <= 0:
            new_shot = Shot(self.position.x, self.position.y, constants.SHOT_RADIUS, self.rotation)
            self.shot_timer = constants.PLAYER_SHOT_COOLDOWN
            self.shots.append(new_shot)