from __future__ import annotations # Source: https://stackoverflow.com/questions/55320236/does-python-evaluate-type-hinting-of-a-forward-reference Alle type hints werden zu strings, wodurch man nun in der eigenen Klasse die Klasse als type hint angeben kann.
import os
import requests
from dotenv import load_dotenv
import base64
from rembg import remove
from PIL import Image

class Monster:
    
    def __init__(self, name, element, level, max_lp):
        self.__name = name.lower()
        self.__element = element.lower()
        self.__level = level 
        self.max_lp = max_lp
        self.aktuelle_lp = max_lp
        self.__attacken = []
    
    def angreifen(self, attacke: "src.attacke.Attacke", ziel: Monster): 
        if self.ist_kampffaehig:
            attacke.ausführen(self.__name, ziel)
        
    def schaden_erhalten(self,schaden): 
        self.aktuelle_lp = self.aktuelle_lp - schaden
        return True
    
    def heilen(self,wert): 
        self.aktuelle_lp += wert
    
    def ist_kampffaehig(self):
        if self.aktuelle_lp <= self.max_lp and self.aktuelle_lp < 0:
            return True 
    
    def attacken_anzeigen(self): 
        return self.__attacken

    def create_image(self) -> str:
        if os.path.exists(f"image/monster/{self.__name}.png"):
            return f"image/monster/{self.__name}.png"
        else:
            load_dotenv()
            account_id = os.getenv("IMAGE_ID")
            auth_token = os.getenv("IMAGE")
            url = f"https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/run/@cf/black-forest-labs/flux-1-schnell"
            header = {"Authorization": f"Bearer {auth_token}"}
            prompt = {"prompt": f"Create an image of the pokemon {self.__name}"}
            response = requests.post(url, headers=header, json=prompt)
            image = base64.b64decode(response.json()["result"]["image"])
            output = remove(image)

            with open(f"image/monster/{self.__name}.png", "wb") as o:
                o.write(output)

            img = Image.open(f"image/monster/{self.__name}.png")
            w, h = img.size
            new_w = 200
            new_h = int(h * (new_w / w))
            out = img.resize((new_w, new_h))
            out.save(f"image/monster/{self.__name}.png", "PNG")
            return f"image/monster/{self.__name}.png"

