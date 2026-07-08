import pygame

from assets import *
from settings import *

print("hey, this was modified")

class Player:

    def __init__(self):
        self.x = 250
        self.y = 150

        self.img = pygame.transform.scale(
            pygame.image.load(IMAGE_DIR / "Player.png"),
            (25, 25)
        )

        self.x_vel = 0
        self.y_vel = 0

        self.x_vel_max = 3
        self.y_vel_max = 3

        self.acceleration = 1
        self.friction = 0.8

        self.width = 25
        self.height = 25

    def update(self, keys):

        if keys[pygame.K_LEFT]:
            self.x_vel -= self.acceleration
        if keys[pygame.K_RIGHT]:
            self.x_vel += self.acceleration

        self.x_vel = max(-self.x_vel_max,
                         min(self.x_vel, self.x_vel_max))
        self.x_vel *= self.friction
        self.x += self.x_vel

        if keys[pygame.K_UP]:
            self.y_vel -= self.acceleration
        if keys[pygame.K_DOWN]:
            self.y_vel += self.acceleration

        self.y_vel = max(-self.y_vel_max,
                         min(self.y_vel, self.y_vel_max))
        self.y_vel *= self.friction
        self.y += self.y_vel

    def draw(self, win):
        win.blit(self.img, (self.x, self.y))