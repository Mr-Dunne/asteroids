from circleshape import CircleShape
import pygame
import constants
import player

class Shot(CircleShape):
    def __init__(self, x, y, radius, rotation):
        super().__init__(x, y, radius)
        self.velocity = pygame.Vector2(0, 1).rotate(rotation) * constants.PLAYER_SHOOT_SPEED

    def update(self, dt):
        self.position += self.velocity * dt

    def draw(self, screen):
        pygame.draw.circle(screen, ("red"), (self.position), self.radius)
