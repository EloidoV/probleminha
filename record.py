import pyautogui
from pynput.keyboard import Listener
from pynput import keyboard
import time
import json
import os

def create_folder(folder_name):
    if not os.path.isdir(folder_name):
        print('Criando pasta ',folder_name)
        os.mkdir(folder_name)

class Rec:
    def __init__(self):
        self.count = 0
        self.coordinates = []
        self.temp_bush = []
        create_folder('my_flags')

    def photo(self):
        x, y = pyautogui.position()
        screen_shot = pyautogui.screenshot(region=(x - 9 , y - 9, 18, 18))
        path = os.path.join(os.path.dirname(__file__), "my_flags", "flag_{0}.png".format(self.count))
        screen_shot.save(path)
        self.count = self.count + 1
        infos = {
            "path": path,
            "wait": 0,
            "direction": [],
            "start": None
        }
        self.coordinates.append(infos)
        print('Imagem capturada com sucesso')
        
    def tick(self):
        last_coordinates = self.coordinates[-1]
        if last_coordinates["start"] is None:
            last_coordinates["start"] = time.time()
            print('1/2 Iniciando cronômetro') 
        else:
            last_coordinates["wait"] = time.time() - last_coordinates["start"]
            del last_coordinates["start"]
            print('2/2 Cronômetro parado. Tempo percorrido:', last_coordinates["wait"]) 

    def bush_position(self):
        last_coordinate = self.coordinates[-1]
        last_coordinate["direction"] = self.temp_bush
        self.temp_bush = []
        print('Captura dos bushs concluída', last_coordinate["direction"])
        print('Dados criados:', last_coordinate)


    def set_bush(self):
        x, y = pyautogui.position()
        self.temp_bush.append([x, y])
        print('Capturado posição do bush', self.temp_bush) 

    def key_code(self, key):
        if key == keyboard.Key.esc:
            print('Editando/Criando arquivo infos.json \nFim')
            with open('./infos.json', 'w') as file:
                file.write(json.dumps(self.coordinates))
            return False
        if key == keyboard.Key.insert:
            self.photo()
        if key == keyboard.Key.home:
            self.tick()
        if key == keyboard.Key.page_up:
            self.set_bush()
        if key == keyboard.Key.page_down:
            self.bush_position()

    def start(self):
        with Listener(on_press=self.key_code) as listener:
            listener.join()

record = Rec()
record.start()