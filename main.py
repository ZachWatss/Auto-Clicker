import time
import threading



from pynput.mouse import Button, Controller
from pynput.keyboard import Listener, KeyCode

#variables
d = 0.001
btn = Button.left

#Hotkeys
startKey = KeyCode(char='m')
exit_key = KeyCode(char='k')

class AutoClicker(threading.Thread):
    def __init__(self, d, btn):
        super().__init__()
        self.d = d
        self.btn = btn
        self.clicking = False
        self.active = True

    def star_click(self):
        self.clicking = True

    def stop_click(self):
        self.clicking = False

    def exit(self):
        self.stop_click()
        self.active = False
    def run(self):
        while self.active:
            while self.clicking:
                mouse_controller.click(self.btn)
                time.sleep(self.d)

mouse_controller = Controller()

clicker = AutoClicker(d, btn)
clicker.start()

#hotKey listener
def on_press(k):
    if k == startKey:
        if clicker.clicking:
            clicker.stop_click()
            print("Clicker Stopped")
        else:
            clicker.star_click()
            print("Clicker Started")
    elif k == exit_key:
        clicker.exit()
        print("Exiting")
        return False #Stop Listener

# Start listener for keyboard events
listener = Listener(on_press=on_press)
listener.start()
listener.join()


