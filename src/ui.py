import pygame
from pygame_widgets.button import Button
from src.trainer import Trainer
from src.kampf import Kampf
from src.monster import Monster

background = "image/background.png"

class Button_start:
    def __init__(self, kampf: Kampf, surface = pygame.surface):
        self.surface = surface
        self.Button = Button(self.surface, 450, 700, 50, 80, text = "Start", inactiveColour = (211, 211, 211), hoverColour = (150, 150, 150), onClick = lambda: kampf.kampf_starten())
        
class Health_bar:
    def __init__(self, kampf: Kampf, surface = pygame.Surface):
        self.__filling1 =  kampf.monster1.aktuelle_lp / kampf.monster1.max_lp 
        self.__filling2 =  kampf.monster2.aktuelle_lp / kampf.monster2.max_lp 
        self.surface = surface
    def show(self):
        pygame.draw.rect(self.surface, (255, 0, 0), (100, 100, 200* self.__filling1, 50))
        pygame.draw.rect(self.surface, (255, 0, 0), (600, 100, 200* self.__filling2, 50))

class Button_Inventar:
    def __init__(self, surface = pygame.Surface):
        self.surface = surface
        self.Button = Button(self.surface, 100, 700, 50, 80, text = "Inventory", inactiveColour = (211, 211, 211), hoverColour = (150, 150, 150), onClick = lambda: Inventar.show())


class Inventar:
    def __init__(self, trainer: Trainer, kampf = Kampf, surface = pygame.surface):
        self.items = trainer.inventar
        self.kampf = kampf
    def show(self):
        self.surface.fill((255,255,255))
        self.surface.blit(pygame.image.load(background), (0,0))
        for i, item in enumerate(self.items):
            path = item.create_image()
            img = pygame.image.load(path)
            self.surface.blit(img, ((30+ (i % 3) * 200), (30 + (i//3)*300)))
            button = Button(self.surface, (30+ (i % 3) * 200), (200 + (i//3)*300), 200, 30, text = "Select?", inactiveColour = (211, 211, 211), hoverColour = (150, 150, 150), onClick = lambda: item.anwenden(self.kampf.monster1))

class Button_Team:
    def __init__(self, surface = pygame.Surface):
        self.surface = surface
        self.Button = Button(self.surface, 200, 700, 50, 80, text = "Team", inactiveColour = (211, 211, 211), hoverColour = (150, 150, 150), onClick = lambda: Team.show())

class Team:
    def __init__(self, trainer: Trainer, kampf: Kampf, surface = pygame.Surface):
        self.surface = surface 
        self.team = trainer.team
    def show(self):
        self.surface.fill((255,255,255))
        self.surface.fill((255,255,255))
        self.surface.blit(pygame.image.load(background), (0,0))
        for i, item in enumerate(self.team):
            path = item.create_image()
            img = pygame.image.load(path)
            self.surface.blit(img, ((30+ (i % 3) * 200), (30 + (i//3)*300)))
            button = Button(self.surface, (30+ (i % 3) * 200), (200 + (i//3)*300), 200, 30, text = "Select?", inactiveColour = (211, 211, 211), hoverColour = (150, 150, 150), onClick = lambda: Kampf.monster_wechseln(self.kampf.trainer1, item))
class Avatar:
    def __init__(self, trainer: Trainer, surface = pygame.Surface):
        self.path = trainer.create_image()
        self.surface = surface
    def show(self,position):
        self.surface.fill((255,255,255))
        self.surface.blit(pygame.image.load(background), (0,0))
        self.surface.blit(pygame.image.load(self.path), position)

class Poki:
    def __init__(self, monster: Monster, surface = pygame.Surface):
        self.path = monster.create_image()
        self.surface = surface
    def show(self, position):
        self.surface.fill((255,255,255))
        self.surface.blit(pygame.image.load(background), (0,0))
        self.surface.blit(pygame.image.load(self.path), position)

