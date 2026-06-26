# Third-party packages
import pygame

# Local package
from circleshape import CircleShape
from constants import LINE_WIDTH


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