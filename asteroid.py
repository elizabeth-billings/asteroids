import pygame
import random
import constants
from circleshape import CircleShape
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, constants.LINE_WIDTH)

    def update(self, delta_time: float) -> None:
        self.position += (self.velocity * delta_time)

    def split(self) -> None:
        self.kill()
        if self.radius < constants.ASTEROID_MIN_RADIUS:
            return

        log_event("asteroid_split")

        new_velocity1 = self.velocity.rotate(random.uniform(20, 50))
        new_velocity2 = self.velocity.rotate(-random.uniform(20, 50))
        new_radius = self.radius - constants.ASTEROID_MIN_RADIUS

        asteroid1 = Asteroid(self.position[0], self.position[1], new_radius)
        asteroid2 = Asteroid(self.position[0], self.position[1], new_radius)

        asteroid1.velocity = new_velocity1 * 1.2
        asteroid2.velicty = new_velocity2 * 1.2
