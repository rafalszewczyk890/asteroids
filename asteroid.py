import pygame
import random
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
        
    def update(self, dt):
        self.position += (self.velocity * dt)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            angle = random.uniform(20, 50)
            rotated_velocity = self.velocity.rotate(angle)
            rotated_velocity_second = self.velocity.rotate(-angle)
            new_radius = self.radius - ASTEROID_MIN_RADIUS

            new_asteroid = Asteroid(self.position.x, self.position.y, new_radius)
            new_asteroid.velocity = rotated_velocity * 1.2
            new_asteroid_second = Asteroid(self.position.x, self.position.y, new_radius)
            new_asteroid_second.velocity = rotated_velocity_second