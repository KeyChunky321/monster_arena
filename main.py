from src.attacke import Attacke
from src.monster import Monster
from src.trainer import Trainer
from src.item import Item
from src.kampf import Kampf
import pygame
import pygame_widgets
Schiggy = Monster("schiggy", "erde", 1, 100)
Schiggy.create_image()

pygame.init()
surface = pygame.display.set_mode((1000, 800))
running = True
while running:
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    pygame.display.flip()
    pygame_widgets.update(pygame.event.get())
