from src.trainer import Trainer 
from src.monster import Monster

class Kampf:
    def __init__(self, trainer1: Trainer, trainer2: Trainer):
        self.__trainer1 = trainer1
        self.__trainer2 = trainer2
        self.__monster1 = None
        self.__monster2 = None
        self.__beendet = False
        
    def kampf_starten(self):
        print("------- Der Kampf beginnt -------")
        print(f"Trainer {self.__trainer1} mit {self.__monster1}")
        print(f"Trainer {self.__trainer2} mit {self.__monster2}")
        runde = 1
        while self.__beendet == False:
            self.runde_spielen(runde-1)



    def runde_spielen(self, runde):
        if not self.gewinner_ermitteln:
            print(f"Gewinner: {self.__beendet}" if not False else f"Runde {runde}")
            try: 
                attacke1 = self.__monster1.attacken_anzeigen[runde]
                attacke2 = self.__monster2.attacken_anzeigen[runde]
            except IndexError:
                runde -= 4
                attacke1 = self.__monster1.attacken_anzeigen[runde]
                attacke2 = self.__monster2.attacken_anzeigen[runde]
            self.__monster1.angreifen(attacke1, self.__monster2)
            
            self.__monster2.angreifen(attacke2, self.__monster1)
        else:
            self.__beendet = self.gewinner_ermitteln()

    def monster_wechseln(self, trainer: Trainer, monster: Monster):
        if trainer == self.__trainer1:
            self.__monster1 = monster
        elif trainer == self.__trainer2:
            self.__monster2 = monster
    def gewinner_ermitteln(self):
        pass