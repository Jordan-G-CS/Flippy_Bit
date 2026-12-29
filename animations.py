# gonna try make game animations here

import pygame

pygame.init()

color = (0,0,200)
rect_color = (0,128,0)


# Creating board
canvas = pygame.display.set_mode((800, 800))

# Title of scren
pygame.display.set_caption("Flippy Bit Game")
exit = False

while not exit:
    canvas.fill(color)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
        	exit = True
    # pos,pos,width,height
    pygame.draw.rect(canvas, rect_color, pygame.Rect(0,650,800,150))
	# this isn't a bug
    pygame.display.update()