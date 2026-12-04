from src.attacke import Attacke
from src.monster import Monster
from src.trainer import Trainer
from src.item import Item
from src.kampf import Kampf
#import pygame
#import pygame_widgets
Schiggy = Monster("schiggy", "wasser", 1, 100)

Bisasam = Monster("Bisasam", "Pflanze", 1, 100)

Ava = Trainer("Ava")
Maex = Trainer("maex")

Ava.monster_hinzufuegen(Bisasam)
Maex.monster_hinzufuegen(Schiggy)


Rankenhieb = Attacke("raNkenhIeb", 25, "pflanze")
Bisasam.attacken_hinzufügen(Rankenhieb)

Blubber = Attacke("Blubber", 24, "wasser")
Schiggy.attacken_hinzufügen(Blubber)

kampf1 = Kampf(Ava, Maex)
kampf1.monster_wechseln(Ava, Bisasam)
kampf1.monster_wechseln(Maex, Schiggy)
kampf1.kampf_starten()