#pygametest.py
import os

os.environ["SDL_VIDEO_CENTERED"] = "1"
os.environ["SDL_VIDEODRIVER"] = "windows"

import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Window Test")

clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit

    screen.fill("red")
    pygame.display.flip()
    clock.tick(60)