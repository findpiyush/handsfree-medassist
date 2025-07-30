import pyautogui
from keyboard import Button
import cv2

hoverTime = 3
hoverButton = None
buttonList = [Button([400, 0], "play"), Button([400, 550], "pause"), Button([0,200],"prev",[200,400]), Button([1050,200],"next",[200,400])]
capture = cv2.VideoCapture(1)

while True:
    isTrue,img = capture.read()
    x,y = pyautogui.position()
    cv2.putText(img, f"{x},{y}", (0,100), cv2.FONT_HERSHEY_TRIPLEX, 1, (255,0,0), 2)
    img = buttonList[0].drawAll(img,buttonList)
    #print(x,y)
    

    cv2.imshow('Video',img)

    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break

capture.release()
    
