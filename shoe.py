import pygame
pygame.init()
screen = pygame.display.set_mode((800,800))
pygame.display.set_caption("Shoe Design")

screen.fill((0, 0, 0))


pygame.draw.rect(screen, (255, 255, 255), (400, 100, 600, 100)) #shoe bottom
pygame.draw.rect(screen, (200, 100, 0), (200, 700, 600, 400)) #shoe body
pygame.draw.rect(screen, (255, 255, 255), (100, 250, 200, 20)) #shoelace 1
pygame.draw.rect(screen, (255, 255, 255), (300, 100, 200, 20)) #shoelace 2
pygame.draw.rect(screen, (255, 255, 255), (400, 650, 200, 20)) #shoelace 3

pygame.draw.ellipse(screen, (255,255,255), (150, 150, 200,100)) #color spot on shoe

#pygame.draw.ellipse(screen, (0,0,0), (-100, 100, 600, 400)) #large oval to cut out shoe shape

pygame.display.flip()

