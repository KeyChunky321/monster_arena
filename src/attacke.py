from monster import Monster

class Attacke:
    
    def __init__(self, name, schaden, element):
        self.__name = name
        self.__schaden = schaden
        self.__element = element
        
    def ausfuehren(self, ziel: Monster):
        if ziel.schaden_erhalten(self.__schaden):
            return True
        
