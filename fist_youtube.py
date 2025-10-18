import cv2
import mediapipe as mp
import time
import pyautogui
import subprocess
import pygetwindow as gw
import mss
import numpy as np

def open_webbrowser(url):
    subprocess.Popen(["C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe", "--start-maximized", url])
    time.sleep(2)
    for window in gw.getWindowsWithTitle("Google"):
        # Move to screen 1 (0,0 top-left of primary screen)
        window.moveTo(0, 0)
        window.maximize()

def action_facebook():
    open_webbrowser('https://www.facebook.com/')
    time.sleep(2)
    pyautogui.moveTo(1774, 150)
    pyautogui.click()
    time.sleep(1)
    pyautogui.moveTo(1691, 250)
    pyautogui.click()
    time.sleep(1)
    pyautogui.write('Phornpailin Khonthad', interval=0.1)
    pyautogui.moveTo(1718, 355)
    pyautogui.click()
    time.sleep(1)
    pyautogui.moveTo(1747, 600)
    pyautogui.click()

def action_youtube_music():
    location = (80, 994)
    open_webbrowser('https://music.youtube.com/')
    while not is_ready(location[0], location[1], (255, 255, 255)):
        time.sleep(0.5)
    pyautogui.moveTo(location[0], location[1])
    pyautogui.click()
    
def is_ready(x, y, color):
    return color == find_color(x, y)

def find_color(x, y):
    with mss.mss() as sct:
        monitor = sct.monitors[1]  # 1 = primary screen
        screenshot = np.array(sct.grab(monitor))
        b, g, r, a = screenshot[y, x]
        return (b, g, r)
    
# Initialize MediaPipe Hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.9)
mp_draw = mp.solutions.drawing_utils

# Open webcam
cap = cv2.VideoCapture(0)
calling = False
music = False
counter = 0
frames = 15
while True:
    ret, frame = cap.read()
    if not ret:
        break
    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb)
    call_sign = False
    youtube_music = False
    # hand_score = results.multi_hand_landmarks + results.multi_handedness
    if results.multi_handedness is not None:
        if results.multi_handedness[0].classification[0].score > .9 and results.multi_handedness[0].classification[0].label == "Right":
            if results.multi_hand_landmarks and len(results.multi_hand_landmarks) == 1:
                hand_landmarks = results.multi_hand_landmarks[0]
                call_landmarks = [
                    hand_landmarks.landmark[4].y < hand_landmarks.landmark[3].y,
                    hand_landmarks.landmark[20].x < hand_landmarks.landmark[18].x,
                    hand_landmarks.landmark[8].x > hand_landmarks.landmark[6].x,
                    hand_landmarks.landmark[12].x > hand_landmarks.landmark[10].x,
                    hand_landmarks.landmark[16].x > hand_landmarks.landmark[14].x
                ]
                one_finger_landmarks = [
                    hand_landmarks.landmark[8].y < hand_landmarks.landmark[6].y,
                    hand_landmarks.landmark[12].y > hand_landmarks.landmark[10].y,
                    hand_landmarks.landmark[16].y > hand_landmarks.landmark[14].y,
                    hand_landmarks.landmark[20].y > hand_landmarks.landmark[18].y
                ]
                
                if all(call_landmarks):
                    counter+=1
                    print(counter)
                    if counter > frames:
                        action_facebook()
                        print("Reset")
                        counter = 0                
                elif all(one_finger_landmarks):
                    counter+=1
                    print(counter)
                    if counter > frames:
                        action_youtube_music()
                        print("Reset")
                        counter = 0
                else:
                    print("Reset")
                    counter = 0
                mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
    cv2.imshow('Gesture automation', frame)
    if cv2.waitKey(1) & 0xFF == 27:
        break
cap.release()
cv2.destroyAllWindows()
