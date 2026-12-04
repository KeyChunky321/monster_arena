from src.trainer import Trainer 
from src.monster import Monster
import random
import time
class Kampf:
    def __init__(self, trainer1: Trainer, trainer2: Trainer):
        self.trainer1 = trainer1
        self.trainer2 = trainer2
        self.monster1 = None
        self.monster2 = None
        self.__beendet = False
        
    def kampf_starten(self):
        print("------- Der Kampf beginnt -------")
        print(f"Trainer {self.trainer1} mit {self.monster1}")
        print(f"Trainer {self.trainer2} mit {self.monster2}")
        time.sleep(5)
        runde = 0
        while not self.__beendet:
            runde += 1
            self.runde_spielen(runde)
            self.__beendet = self.gewinner_ermitteln()



    def runde_spielen(self, runde):
        
        print(f"Gewinner: {self.__beendet}" if not self.__beendet == False else f"Runde {runde + 1}")

        if not self.gewinner_ermitteln():
            print(self.monster1.aktuelle_lp)
            print(self.monster2.aktuelle_lp)
            attacke1 = self.monster1.attacken_anzeigen()[random.randint(0, len(self.monster1.attacken_anzeigen())-1)]
            attacke2 = self.monster2.attacken_anzeigen()[random.randint(0, len(self.monster1.attacken_anzeigen())-1)]
            time.sleep(1)
            self.monster1.angreifen(attacke1, self.monster2)
            print(f"{self.monster1} greift mit {attacke1} an.")
            time.sleep(1)    
            self.monster2.angreifen(attacke2, self.monster1)
            print(f"{self.monster2} greift mit {attacke2} an.")
            time.sleep(1)

    def monster_wechseln(self, trainer: Trainer, monster: Monster):
        if trainer == self.trainer1:
            self.monster1 = monster
        elif trainer == self.trainer2:
            self.monster2 = monster
    def gewinner_ermitteln(self):
        if self.monster1.ist_kampffaehig() and self.monster2.ist_kampffaehig():
            return False
        elif self.monster1.ist_kampffaehig and not self.monster2.ist_kampffaehig():
            print(self.monster1)
            return True
        elif self.monster2.ist_kampffaehig and not self.monster1.ist_kampffaehig():
            print(self.monster2)
            return True

            

