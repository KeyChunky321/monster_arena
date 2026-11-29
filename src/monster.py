from __future__ import annotations # Source: https://stackoverflow.com/questions/55320236/does-python-evaluate-type-hinting-of-a-forward-reference
from attacke import Attacke
class Monster:
    
    def __init__(self, name, element, level, max_lp):
        self.__name = name
        self.__element = element
        self.__level = level 
        self.__max_lp = max_lp
        self.__aktuelle_lp = max_lp
        self.__attacken = []
    
    def angreifen(self, attacke: Attacke, ziel: Monster): 
        if self.ist_kampffaehig:
            attacke.ausführen(self.__name, ziel)
        
    def schaden_erhalten(self,schaden): 
        self.__aktuelle_lp = self.__aktuelle_lp - schaden
        return True
    
    def heilen(self,wert): 
        self.__aktuelle_lp += wert
    
    def ist_kampffaehig(self):
        if self.__aktuelle_lp <= self.__max_lp and self.__aktuelle_lp < 0:
            return True 
    
    def attacken_anzeigen(self): 
        return self.__attacken
    