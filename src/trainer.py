from src.monster import Monster
from src.item import Item
import os
import requests
from dotenv import load_dotenv
import base64
from rembg import remove
from PIL import Image

class Trainer:
    
    def __init__(self, name):
        self.__name = name.lower()
        self.team = []
        self.inventar = [] 
    def __str__(self):
        return self.__name
    def monster_hinzufuegen(self, monster: Monster):
        if len(self.team) <= 5:
            if not monster in self.team:
                self.team.append(monster)
            
    
    def monster_entfernen(self, monster: Monster):
        try:
            self.team.remove(monster)
        except ValueError:
            pass

    
    def team_anzeigen(self):
        return self.team
    
    def item_hinzufuegen(self, item: Item):
        self.inventar.append(item)

    def create_image(self) -> str:
        if os.path.exists(f"image/trainer/{self.__name}.png"):
            return f"image/trainer/{self.__name}.png"
        else:
            load_dotenv()
            account_id = os.getenv("IMAGE_ID")
            auth_token = os.getenv("IMAGE")
            url = f"https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/run/@cf/black-forest-labs/flux-1-schnell"
            header = {"Authorization": f"Bearer {auth_token}"}
            prompt = {"prompt": f"Create an image of the pokemon trainer {self.__name}"}
            response = requests.post(url, headers=header, json=prompt)
            image = base64.b64decode(response.json()["result"]["image"])
            output = remove(image)

            with open(f"image/trainer/{self.__name}.png", "wb") as o:
                o.write(output)

            img = Image.open(f"image/trainer/{self.__name}.png")
            w, h = img.size
            new_w = 200
            new_h = int(h * (new_w / w))
            out = img.resize((new_w, new_h))
            out.save(f"image/trainer/{self.__name}.png", "PNG")
            return f"image/trainer/{self.__name}.png"