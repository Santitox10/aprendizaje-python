import time
from pynput import mouse
import threading

clicking = False
mouse_controller = mouse.Controller()

def toggle_clicking(key):
    global clicking
    if str(key) == "'a'": 
        clicking = not clicking
        if clicking:
            print("Autoclick activado")
        else:
            print("Autoclick desactivado")
    elif str(key) == "'b'": 
        print("Saliendo...")
        listener.stop()

from pynput import keyboard
listener = keyboard.Listener(on_press=toggle_clicking)
listener.start()

while True:
    if clicking:
        time.sleep(0.0001)
        mouse_controller.click(mouse.Button.left, 1)
