import pyautogui
from keyboard import Button
import cv2
import numpy as np
import keyMap

screen_width, screen_height = pyautogui.size()
print(screen_width,screen_height,screen_width//2,screen_height//2)

screens= keyMap.create_screens()

callScreen = screens["call"]
homeScreen = screens["home"]
mediaScreen = screens["mediaPlayer"]

buttonList = homeScreen

capture = cv2.VideoCapture(1)
cam_width = 640
cam_height = 360

x_offset = (screen_width - cam_width) // 2
y_offset = (screen_height - cam_height) // 2


while True:
    isTrue,img = capture.read()
    background = np.zeros((screen_height, screen_width,3), dtype=np.uint8)
    if not isTrue:
        continue
    img = cv2.resize(img,[cam_width,cam_height])
    background[y_offset:y_offset + cam_height, x_offset:x_offset + cam_width] = img
    x,y = pyautogui.position()
    cv2.putText(background, f"{x},{y}", (0,100), cv2.FONT_HERSHEY_TRIPLEX, 1, (255,0,0), 2)
    background = buttonList[0].drawAll(background,buttonList)
    #print(x,y)
    

    for button in buttonList:
        bw,bh = button.size
        bx,by = button.pos

        if(bx< x < bx+bw and by<y<by+bh):
            button.draw(background, (255,0,0))
            if button.text == "home":
                buttonList = homeScreen
            elif button.text == "Spotify" or button.text == "Youtube" or button.text == "Audible":
                buttonList = mediaScreen
            elif button.text== "CALL":
                buttonList = callScreen
            

    
    
    cv2.imshow('background',background)
    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break
capture.release()
    
