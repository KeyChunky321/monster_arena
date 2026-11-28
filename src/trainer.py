class Trainer:
    
    def __init__(self, name):
        self.__name = name
        self.__team = []
        self.__inventar = []
    
    def monster_hinzufuegen(self, monster):
        self.__team.append(monster)
    
    def monster_entfernen(self, monster):
        self.__team.remove(monster)

    
    def team_anzeigen(self):
        return self.__team
    
    def item_hinzufuegen(self, item):
        self.__inventar.append(item)