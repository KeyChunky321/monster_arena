
class Attacke:
    
    def __init__(self, name, schaden, element):
        self.__name = name
        self.__schaden = schaden
        self.__element = element
        
    def ausfuehren(self, ziel: "src.monster.Monster"): #Es gab ansonsten einen Cirular Import und ich weiß nicht, wei man das sonst fixen kann
        if ziel.schaden_erhalten(self.__schaden):
            return True
        
