import pyautogui
from keyboard import Button
import cv2
screen_width, screen_height = pyautogui.size()
print(screen_width,screen_height,screen_width//2,screen_height//2)

thick = 200


buttonsHor = [Button([0, 0], "play", [screen_width//2,thick]), Button([screen_width//2, 0], "pause", [screen_width,thick])]
buttonsVer =[Button([0,thick+100],"prev",[thick,screen_height-thick-150]), Button([screen_width-thick,thick+100],"next",[thick,screen_height-thick-150])]


buttonList = buttonsHor+buttonsVer
capture = cv2.VideoCapture(1)
# cv2.namedWindow('webcam', cv2.WINDOW_NORMAL)
# cv2.setWindowProperty('webcam',cv2.WND_PROP_FULLSCREEN,cv2.WINDOW_FULLSCREEN)

while True:
    isTrue,img = capture.read()
    if isTrue:
        img = cv2.resize(img,(screen_width,screen_height))


    x,y = pyautogui.position()
    cv2.putText(img, f"{x},{y}", (0,100), cv2.FONT_HERSHEY_TRIPLEX, 1, (255,0,0), 2)
    img = buttonList[0].drawAll(img,buttonList)
    #print(x,y)
    
    for button in buttonList:
        bw,bh = button.size
        bx,by = button.pos

        if(bx< x < bx+bw):
            button.draw(img, (255,0,0))
    cv2.imshow('Video',img)
    #cv2.imshow('webcam',img)

    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break

capture.release()
    
