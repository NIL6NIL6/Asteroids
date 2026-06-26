# Third-party packages
import pygame

# Local package
from circleshape import CircleShape
from constants import (
    LINE_WIDTH,
    PLAYER_RADIUS,
    PLAYER_SHOOT_COOLDOWN_SECONDS,
    PLAYER_SHOOT_SPEED,
    PLAYER_SPEED,
    PLAYER_TURN_SPEED,
)
from shot import Shot


class Player(CircleShape):
    """
    Class defining the player.
    """

    def __init__(self, x: int, y: int) -> None:
        """
        Player constructor.

        Parameters
        ----------
        x: int
            The initial x position of the Player.
        y: int
            The initial y position of the Player.
        """
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0.0
        self.cooldown = 0.0

    def rotate(self, dt: float) -> None:
        self.rotation += PLAYER_TURN_SPEED * dt

    def move(self, dt: float) -> None:
        forward = pygame.Vector2(0, 1).normalize().rotate(self.rotation)
        self.position += forward * PLAYER_SPEED * dt
    
    def shoot(self) -> None:
        if self.cooldown > 0.0:
            return
        self.cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS
        shot = Shot(self.position.x, self.position.y)
        forward = pygame.Vector2(0, 1).normalize().rotate(self.rotation)
        shot.velocity = forward * PLAYER_SHOOT_SPEED

    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen: pygame.Surface):
        pygame.draw.polygon(
            screen, "white", self.triangle(), LINE_WIDTH
        )
    
    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()
        # Move
        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        # Shoot
        if keys[pygame.K_SPACE]:
            self.shoot()
        if self.cooldown > 0.0:
            self.cooldown -= dt

