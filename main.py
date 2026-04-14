from time import sleep
import pyautogui
from actions import move_to_and_click, get_seed, load_file
from challenge import minigame
import threading
import pynput


def run():
  count = 0
  load_infos = load_file()
  while not th_event.is_set():
    print('Macro iniciado')
    for item in load_infos:
      print('Turno: ', item)
      while not th_event.is_set():
        print('Procurando flag...')
        position_in_map = pyautogui.locateOnScreen(item['path'], confidence=0.82)
        if count == 6:
          count = 0
          break
        count = count + 1
        if position_in_map != None:
          print('Flag encontrada')
          count = 0
          if th_event.is_set():
             return
          move_to_and_click(position_in_map)
          print('Andando até a flag...')
          sleep(item['wait'])
          if th_event.is_set():
             return
          print('Tempo de espera terminada')
          check_position = pyautogui.locateOnScreen(item['path'], confidence=0.80)
          if check_position == None:
            get_seed(item['direction'])
            if th_event.is_set():
              return
            minigame(th_event)
            if th_event.is_set():
              return
            break

running = False
global th_event
th_event = threading.Event()

def key_code(key):
    global running
    if pynput.keyboard.Key.esc == key:
        return False
    if pynput.keyboard.Key.delete == key:
        if not running:
            print('run...')
            running = True
            th_count = threading.Thread(target=run)
            th_count.start()

with pynput.keyboard.Listener(on_press=key_code) as listener:
  listener.join()