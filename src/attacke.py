import os
from dotenv import load_dotenv
import requests
import base64
from rembg import remove
from PIL import Image

class Attacke:
    
    def __init__(self, name, schaden, element): #Initialisieren der Klasse, Attribut definieren
        self.__name = name.lower()
        self.__schaden = schaden
        self.__element = element.lower()

    def get_schaden(self): #Getter Methode um den Schaden auszulesen
         return self.__schaden
    def ausfuehren(self, ziel): #Ziel ist ein Objekt vom Typ Monster; dann führt der Code die Funktion schaden_erhalten() des Objektes aus
        if ziel.schaden_erhalten(self.get_schaden()): 
            return True #Synchrone Anweisung, erfordert eine Rückmeldung

    def create_image(self) -> str: #Unwichtig für uns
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
    
    
        
