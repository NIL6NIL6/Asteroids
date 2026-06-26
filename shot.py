# Third-party packages
import pygame

# Local package
from circleshape import CircleShape
from constants import LINE_WIDTH, SHOT_RADIUS


class Shot(CircleShape):
    def __init__(self, x: float, y: float):
        super().__init__(x, y, SHOT_RADIUS)

    def draw(self, screen: pygame.Surface) -> None:
        """
        Draws the bullet on the screen.

        Parameters
        ----------
        screen: pygame.Surface
            The surface to draw the bullet on.
        """
        pygame.draw.circle(
            screen, "white", self.position, self.radius, LINE_WIDTH
        )

    def update(self, dt: float) -> None:
        """
        Updates the bullet's position based on its velocity.

        Parameters
        ----------
        dt: float
            The time delta since the last update.
        """
        self.position += self.velocity * dt
