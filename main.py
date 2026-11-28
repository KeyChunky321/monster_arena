from src.attacke import Attacke
from src.monster import Monster
from src.trainer import Trainer
from src.item import Item
from src.kampf import Kampf


# Attacken erstellen
feuerball = Attacke("Feuerball", 25, "Feuer")
wasserstrahl = Attacke("Wasserstrahl", 20, "Wasser")
pflanzenpeitsche = Attacke("Pflanzenpeitsche", 15, "Pflanze")


# Monster erstellen
glumanda = Monster("Glumanda", "Feuer", 5, 100)
schiggy = Monster("Schiggy", "Wasser", 5, 110)
bisasam = Monster("Bisasam", "Pflanze", 5, 105)


# Attacken zuordnen
glumanda.attacken.append(feuerball)
schiggy.attacken.append(wasserstrahl)
bisasam.attacken.append(pflanzenpeitsche)


# Trainer erstellen
ash = Trainer("Ash")
misty = Trainer("Misty")


# Monster den Trainern zuordnen
ash.monster_hinzufuegen(glumanda)
ash.monster_hinzufuegen(bisasam)

misty.monster_hinzufuegen(schiggy)


# Items erstellen
trank = Item("Trank", "Heilt 30 Lebenspunkte", 30)

ash.item_hinzufuegen(trank)


# Teams anzeigen
ash.team_anzeigen()
misty.team_anzeigen()


# Kampf erstellen
kampf = Kampf(ash, misty)


# Monster auswählen
kampf.monster_wechseln(ash, glumanda)
kampf.monster_wechseln(misty, schiggy)


# Kampf starten
kampf.kampf_starten()
