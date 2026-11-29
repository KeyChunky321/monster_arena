from src.monster import Monster
import os
import requests
from dotenv import load_dotenv
import base64
from rembg import remove
from PIL import Image

class Item:
    
    def __init__(self, name, beschreibung, heilwert):
        self.__name = name
        self.__beschreibung = beschreibung
        self.__heilwert = heilwert
        
    def anwenden(self, monster: Monster):
        monster.heilen(self.__heilwert)

    def create_image(self) -> str:
        if os.path.exists(f"image/items/{self.__name}.png"):
            return f"image/items/{self.__name}.png"
        else:
            load_dotenv()
            account_id = os.getenv("IMAGE_ID")
            auth_token = os.getenv("IMAGE")
            url = f"https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/run/@cf/black-forest-labs/flux-1-schnell"
            header = {"Authorization": f"Bearer {auth_token}"}
            prompt = {"prompt": f"Create an image of the pokemon item (a healing potion or something similiar){self.__name}"}
            response = requests.post(url, headers=header, json=prompt)
            image = base64.b64decode(response.json()["result"]["image"])
            output = remove(image)

            with open(f"image/items/{self.__name}.png", "wb") as o:
                o.write(output)

            img = Image.open(f"image/items/{self.__name}.png")
            w, h = img.size
            new_w = 200
            new_h = int(h * (new_w / w))
            out = img.resize((new_w, new_h))
            out.save(f"image/items/{self.__name}.png", "PNG")
            return f"image/items/{self.__name}.png"