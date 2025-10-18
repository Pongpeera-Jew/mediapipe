import pyautogui
import time
import cv2
import numpy as np
import mss

def color(x, y):
    with mss.mss() as sct:
        monitor = sct.monitors[1]  # 1 = primary screen
        screenshot = np.array(sct.grab(monitor))
        b, g, r, a = screenshot[y, x]  # pixel at (x=300, y=200)
        print("BGR:", b, g, r)

while True:
    print("Move your mouse to the spot in the next 5 seconds...")
    time.sleep(5)

    x, y = pyautogui.position()
    print(f"Mouse is at: X={x}, Y={y}")
    color(x, y)
    
