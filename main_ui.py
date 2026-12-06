from src.attacke import Attacke
from src.monster import Monster
from src.trainer import Trainer
from src.item import Item
from src.kampf import Kampf
from src.ui import Avatar, Health_bar, Button_Inventar, Inventar, Button_Team, Team, Poki, Button_start 
import pygame
import pygame_widgets

pygame.init()
surface = pygame.display.set_mode((1000, 800))

Schiggy = Monster("schiggy", "wasser", 1, 100)
Bisasam = Monster("Bisasam", "Pflanze", 1, 100)
Ava = Trainer("Ava")
Max = Trainer("maex")
Rankenhieb = Attacke("rankenhieb", 10, "pflanze")
Aquaknarre = Attacke("aQuaknaRRe", 12, "wasser")

Schiggy.attacken_hinzufügen(Rankenhieb)
Bisasam.attacken_hinzufügen(Aquaknarre)

Ava.monster_hinzufuegen(Schiggy)
Max.monster_hinzufuegen(Bisasam)

kampf1 = Kampf(Ava, Max)
kampf1.monster_wechseln(Ava, Schiggy)
kampf1.monster_wechseln(Max, Bisasam)

health = Health_bar(kampf1, surface)
button_start = Button_start(kampf1, surface)

schiggy_image = Poki(Schiggy,surface)
bisasam_image = Poki(Bisasam, surface)

bg = pygame.image.load("image/background.png").convert()
running = True
while running:
    events = pygame.event.get()
    for event in events:
        if event.type == pygame.QUIT:
            running = False

    if not kampf1.beendet:
        kampf1.runde_spielen(kampf1.runde)
    else:
        pass
    surface.blit(bg, (0,0))
    health.show()
    schiggy_image.show((100, 600))
    bisasam_image.show((700, 600))
    
    pygame_widgets.update(events)

    pygame.display.update()

pygame.quit()

    




