from src.monster import Monster
from src.item import Item
class Trainer:
    
    def __init__(self, name):
        self.__name = name
        self.__team = []
        self.__inventar = []
    
    def monster_hinzufuegen(self, monster: Monster):
        self.__team.append(monster)
    
    def monster_entfernen(self, monster: Monster):
        self.__team.remove(monster)

    
    def team_anzeigen(self):
        return self.__team
    
    def item_hinzufuegen(self, item: Item):
        self.__inventar.append(item)