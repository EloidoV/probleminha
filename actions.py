import json
from time import sleep
import my_keyboard
import button
import pyautogui

def exec_hotkey(hotkey, delay=0.5):
  if type(hotkey) == list:
    for item in hotkey:
      my_keyboard.press(button.key[item['button'].upper()], item['delay'])
    return
  my_keyboard.press(button.key[hotkey], delay)

def move(location):
  x, y = pyautogui.center(location)
  pyautogui.moveTo(x, y, 0.1)

def move_to_and_click(location):
  move(location)
  pyautogui.click()

def get_seed(position):
  if len(position) == 0: 
    return
  for i in position:
    print('Coletando grama')
    pyautogui.moveTo(i[0], i[1], 0.1)
    exec_hotkey('BACKSPACE')
    pyautogui.click()
    sleep(4)


def load_file():
  print('Carregando arquivo infos.json')
  with open('infos.json', 'r') as file:
      info = file.read()
  return json.loads(info)
