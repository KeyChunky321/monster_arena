class Item:
    
    def __init__(self, name, beschreibung, heilwert):
        self.__name = name
        self.__beschreibung = beschreibung
        self.__heilwert = heilwert
        
    def anwenden(self, monster):
        monster.heilen(self.__heilwert)