import pyautogui
import keyboard
from time import sleep


MIDDLE_POSITION = (956, 591)

def is_challange():
    return pyautogui.locateOnScreen('is_minigame.png', confidence=0.8)

def minigame():
    print('Checando minigame')
    sleep(1.5)
    if is_challange():
        print('espernado para clicar')
        pyautogui.sleep(10)
        pyautogui.moveTo(*MIDDLE_POSITION)
        pyautogui.sleep(0.5)
        pyautogui.click()
        print('clickei')
        sleep(5)


