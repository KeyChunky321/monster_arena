from __future__ import annotations # Source: https://stackoverflow.com/questions/55320236/does-python-evaluate-type-hinting-of-a-forward-reference Alle type hints werden zu strings, wodurch man nun in der eigenen Klasse die Klasse als type hint angeben kann.
from src.attacke import Attacke
import os
import requests
from dotenv import load_dotenv
import base64
from rembg import remove
from PIL import Image

class Monster:
    
    def __init__(self, name, element, level, max_lp): #Initialisieren, attribute
        self.name = name.lower()
        self.__element = element.lower()
        self.__level = level 
        self.max_lp = max_lp
        self.aktuelle_lp = max_lp
        self.__attacken = []
    def __str__(self): #Unwichtig
        return self.name
    def angreifen(self, attacke: Attacke, ziel: Monster): #Attacke wird mit der funktion ausführen() des übergebenen Objektes vom Typ Attacke ausgeführt
        if self.ist_kampffaehig():
            attacke.ausfuehren(ziel)

        
    def schaden_erhalten(self,schaden): #Schaden wird von aktuellen LP abgezogen
        self.aktuelle_lp = self.aktuelle_lp - schaden
        return True
    
    def heilen(self,wert):  #Heilungs
        self.aktuelle_lp += wert
        if self.aktuelle_lp > self.max_lp:
            self.aktuelle_lp = self.max_lp
    
    def ist_kampffaehig(self):
        if not self.aktuelle_lp <= 0:
            return True 
        else:
            return False

    def attacken_hinzufügen(self, attacke: Attacke):
        if len(self.__attacken) <= 3:
            self.__attacken.append(attacke)
    def attacken_anzeigen(self): 
        return self.__attacken

    def create_image(self) -> str:
        if os.path.exists(f"image/monster/{self.name}.png"):
            return f"image/monster/{self.name}.png"
        else:
            load_dotenv()
            account_id = os.getenv("IMAGE_ID")
            auth_token = os.getenv("IMAGE")
            url = f"https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/run/@cf/black-forest-labs/flux-1-schnell"
            header = {"Authorization": f"Bearer {auth_token}"}
            prompt = {"prompt": f"Create an image of the pokemon {self.name}"}
            response = requests.post(url, headers=header, json=prompt)
            try:
                image = base64.b64decode(response.json()["result"]["image"])
                output = remove(image)

                with open(f"image/monster/{self.name}.png", "wb") as o:
                    o.write(output)

                img = Image.open(f"image/monster/{self.name}.png")
                w, h = img.size
                new_w = 200
                new_h = int(h * (new_w / w))
                out = img.resize((new_w, new_h))
                out.save(f"image/monster/{self.name}.png", "PNG")
                return f"image/monster/{self.name}.png"
            except KeyError:
                print(response)

