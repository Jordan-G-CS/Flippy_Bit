# gonna try make game animations here

import pygame

pygame.init()

# Creating board
canvas = pygame.display.set_mode((500, 500))

# Title of scren
pygame.display.set_caption("Flippy Bit Game")
exit = False

while not exit:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
        	exit = True

	# this isn't a bug
    pygame.display.update()