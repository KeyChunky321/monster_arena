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
Mewtow = Monster("mewtow", "psych", 1, 125)
relaxo = Monster("relaxo", "ghost", 1, 135)


Ava = Trainer("Ava")
Max = Trainer("maex")

Rankenhieb = Attacke("rankenhieb", 10, "pflanze")
Aquaknarre = Attacke("aQuaknaRRe", 12, "wasser")
Konfusion = Attacke("konfusion", 13, "psych")
Konfusion = Attacke("konfusion", 13, "psych")
body_slam = Attacke("body_slam", 15, "ghost")



Schiggy.attacken_hinzufügen(Rankenhieb)
Bisasam.attacken_hinzufügen(Aquaknarre)
Mewtow.attacken_hinzufügen(Konfusion)
relaxo.attacken_hinzufügen(body_slam)

Ava.monster_hinzufuegen(Schiggy)
Ava.monster_hinzufuegen(Bisasam)
Ava.monster_hinzufuegen(Mewtow)
Max.monster_hinzufuegen(Schiggy)
Max.monster_hinzufuegen(Bisasam)
Max.monster_hinzufuegen(relaxo)

kampf1 = Kampf(Ava, Max)
kampf1.monster_wechseln(Ava, Schiggy)
kampf1.monster_wechseln(Max, Bisasam)

health = Health_bar(kampf1, surface)
button_start = Button_start(kampf1, surface)

inventory1 = Team(Ava, kampf1, surface)
inventory2 = Team(Max, kampf1, surface)

button_inventory1 = Button_Team(inventory1, 100, 600, surface)
button_inventory2 = Button_Team(inventory2, 700, 600, surface)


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

    Poki(kampf1.monster1, surface).show((100, 600))
    Poki(kampf1.monster2, surface).show((700, 600))
    
    pygame_widgets.update(events)

    pygame.display.update()

pygame.quit()

    




