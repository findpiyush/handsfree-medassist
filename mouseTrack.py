import pyautogui
from keyboard import Button
import cv2
import numpy as np
screen_width, screen_height = pyautogui.size()
print(screen_width,screen_height,screen_width//2,screen_height//2)

thick = 200


buttonsHor = [Button([0, 0], "play", [screen_width//2,thick]), Button([screen_width//2, 0], "pause", [screen_width,thick])]
buttonsVer =[Button([0,thick+100],"prev",[thick,screen_height-thick-150]), Button([screen_width-thick,thick+100],"next",[thick,screen_height-thick-150],"skip")]
buttonList = buttonsHor+buttonsVer

capture = cv2.VideoCapture(1)

# cam_width = int(capture.get(cv2.CAP_PROP_FRAME_WIDTH))
# cam_height = int(capture.get(cv2.CAP_PROP_FRAME_HEIGHT))
# print(f"Current webcam resolution: {cam_width} x {cam_height}")
cam_width = 640
cam_height = 360

background = np.zeros((screen_height, screen_width,3), dtype=np.uint8)
x_offset = (screen_width - cam_width) // 2
y_offset = (screen_height - cam_height) // 2


while True:
    isTrue,img = capture.read()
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

        if(bx< x < bx+bw):
            button.draw(background, (255,0,0))
    cv2.imshow('background',background)
    #cv2.imshow('webcam',img)
    

    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break

capture.release()
    
