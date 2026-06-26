# Standard library
import random

# Third-party packages
import pygame

# Local package
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event


class Asteroid(CircleShape):
    """
    Class defining an asteroid.
    """

    def __init__(self, x: float, y: float, radius: float) -> None:
        """
        Asteroid constructor.

        Parameters
        ----------
        x: float
            The initial x position of the Asteroid.
        y: float
            The initial y position of the Asteroid.
        radius: float
            The radius of the Asteroid.
        """
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        """
        Draws the asteroid on the screen.

        Parameters
        ----------
        screen: pygame.Surface
            The surface to draw the asteroid on.
        """
        pygame.draw.circle(
            screen, "white", self.position, self.radius, LINE_WIDTH
        )

    def update(self, dt: float) -> None:
        """
        Updates the asteroid's position based on its velocity.

        Parameters
        ----------
        dt: float
            The time delta since the last update.
        """
        self.position += self.velocity * dt

    def split(self) -> None:
        """
        Split the asteroid into two smaller asteroids, if and only if
        its radius is greater than the minimum radius.
        """
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        log_event("asteroid_split")
        angle_diff = random.uniform(20, 50)
        velocity_1 = self.velocity.rotate(angle_diff)
        velocity_2 = self.velocity.rotate(-angle_diff)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        asteroid_1 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid_2 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid_1.velocity = velocity_1 * 1.2
        asteroid_2.velocity = velocity_2 * 1.2