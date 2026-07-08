import pygame
import random
from circleshape import CircleShape
from constants import LINE_WIDTH, SCREEN_HEIGHT, SCREEN_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt
    
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return "this was a small asteroid"
        else:
            log_event("asteroid_split")
            random_angle = random.uniform(20, 50)
            new_angle_1 = random_angle
            new_angle_2 = -random_angle
            new_velocity_1 = self.velocity.rotate(new_angle_1)
            new_velocity_2 = self.velocity.rotate(new_angle_2)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            new_asteroid_1 = Asteroid(*self.position, new_radius)
            new_asteroid_2 = Asteroid(*self.position, new_radius)
            new_asteroid_1.velocity = new_velocity_1 * 1.2
            new_asteroid_2.velocity = new_velocity_2 * 1.2
