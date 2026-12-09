from src.trainer import Trainer 
from src.monster import Monster
import random
import time
import inspect
import os

class Kampf:
    def __init__(self, trainer1: Trainer, trainer2: Trainer): #Initialisieren der Klasse, Attribut definieren
        self.trainer1 = trainer1
        self.trainer2 = trainer2
        self.monster1 = None
        self.monster2 = None
        self.beendet = True
        self.runde = 1
        
    def kampf_starten(self): 
        caller = inspect.stack()[1]
        filename = os.path.basename(caller.filename)
        self.beendet = False #self.beendet muss auf False gesetzt werden, damit der Code zur richtigen Zeit in der UI starten kann
        self.runde = 1 # 1. Runde wird eingeläutet
        print("------- Der Kampf beginnt -------")
        print(f"Trainer {self.trainer1} mit {self.monster1}")
        print(f"Trainer {self.trainer2} mit {self.monster2}")
        time.sleep(5) # Kurz warten, damit die print() auch wahrgenommen werden können
        if filename == "main.py": #Unwichtig, nur damit sowohl main_ui.py als auch main.py funktionieren. Prüft den Ort, an dem die Funktion aufgerufen wird.
            while not self.beendet:
                self.runde_spielen(self.runde)
        




    def runde_spielen(self, runde):
        self.beendet = self.gewinner_ermitteln() 
        print(f"Runde {runde + 1}" if not self.beendet else "Gewinner:") #Rundenanzahl ausgeben, sonst gewinner ausgeben
        
        if not self.beendet: # Wenn noch nicht beendet, führt sich diese Verzweigung aus
            print(self.monster1.aktuelle_lp) #Lebenspunkte der Monster ausgeben
            print(self.monster2.aktuelle_lp)
            attacke1 = self.monster1.attacken_anzeigen()[random.randint(0, len(self.monster1.attacken_anzeigen())-1)] #Attacken random nehmen aus der Liste
            attacke2 = self.monster2.attacken_anzeigen()[random.randint(0, len(self.monster1.attacken_anzeigen())-1)]
            time.sleep(1)
            self.monster1.angreifen(attacke1, self.monster2) #Monster greifen an
            print(f"{self.monster1} greift mit {attacke1} an.")
            time.sleep(1)    
            self.monster2.angreifen(attacke2, self.monster1)
            print(f"{self.monster2} greift mit {attacke2} an.")
            time.sleep(1)
        self.runde +=1

    def monster_wechseln(self, trainer: Trainer, monster: Monster): #Monster auswählen
        if trainer == self.trainer1: 
            self.monster1 = monster
        elif trainer == self.trainer2:
            self.monster2 = monster
    def gewinner_ermitteln(self):
        if self.monster1.ist_kampffaehig() and self.monster2.ist_kampffaehig(): # Wenn beide Kampffähig sind, gebe weiterhin für beendet false zurück
            return False
        elif self.monster1.ist_kampffaehig and not self.monster2.ist_kampffaehig(): #sonst den gewinner ermitteln
            print(self.monster1)
            return True
        elif self.monster2.ist_kampffaehig and not self.monster1.ist_kampffaehig():
            print(self.monster2)
            return True

            

