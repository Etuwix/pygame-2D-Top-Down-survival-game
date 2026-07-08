import pygame
import copy
import assets

from settings import *

import player
import world

pygame.init()

WIDTH, HEIGHT = 900, 700
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("potaatti peruna")

clock = pygame.time.Clock()

player = player.Player()

def draw():

    world.draw(WIN)

    player.draw(WIN)

    pygame.display.update()

def main():

    run = True

    while run:

        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

        keys = pygame.key.get_pressed()

        player.update(keys)

        draw()

    pygame.quit()


if __name__ == "__main__":
    main()