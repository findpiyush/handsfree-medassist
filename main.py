from keyboard import Button
import cv2
from head_tracker import HeadTracker
import time
import pyautogui
from androidADB import Dalek
import numpy as np
#work on: adapt the keyboard logic in mouseTrack.py here

#parameters
hoverTime = 3
isDebug = False


#setup
hoverButton = Button(None,"init")
isHovered = False
phone = Dalek()
tracker = HeadTracker(camera_index=1)
capture = tracker.start()
screen_width, screen_height = pyautogui.size()
if not isDebug:
    cv2.namedWindow('Video', cv2.WINDOW_NORMAL)
    cv2.setWindowProperty('Video',cv2.WND_PROP_FULLSCREEN,cv2.WINDOW_FULLSCREEN)
else:
    pass

#lcd
cam_width = 640 
cam_height = 360 
x_offset = (screen_width - cam_width) // 2
y_offset = (screen_height - cam_height) // 2


#button
buttonList = [Button([400, 0], "play"), Button([400, 550], "pause"), Button([0,200],"prev",[200,400]), Button([1050,200],"next",[200,400])]



while True:
    img,landmarks_frame,main_frame,isTrue = tracker.process_frame()
    if (main_frame is None) or not isTrue:
        continue
    
    view = landmarks_frame
    Lcd = np.zeros((screen_height, screen_width,3), dtype=np.uint8)
    if(isDebug):
        x,y = pyautogui.position()
        Lcd = view
    else:
        x ,y = tracker.get_current_position()
        view = cv2.resize(img,[cam_width,cam_height])
        Lcd[y_offset:y_offset + cam_height, x_offset:x_offset + cam_width] = view

    #coods
    cv2.putText(Lcd, f"{x},{y}", (0,100), cv2.FONT_HERSHEY_TRIPLEX, 1, (255,0,0), 2)
    #draw all buttons
    Lcd = buttonList[0].drawAll(Lcd,buttonList)
    
    #check if mouse in button region
    isHovered = False
    for button in buttonList:
        #read
        button_x,button_y = button.pos
        button_width,button_height = button.size
        
        #when hovering over
        if button_x < x < button_x + button_width and button_y < y < button_y+button_height:
            isHovered = True
            if(button!=hoverButton):
                startTime = time.time()
                hoverButton = button
            
            #highlight button
            button.draw(Lcd,(0,0,250))
            #timer logic
            elapsedTime = time.time() - startTime
            cv2.putText(Lcd, f"{elapsedTime:0.2f}", (0,150), cv2.FONT_HERSHEY_TRIPLEX,1,(0,255,0),2)

            #press button
            if(elapsedTime>hoverTime):
                try:
                    #send adb command
                    getattr(phone, button.command)()
                except Exception as e:
                    print(f"{e}")
                #debug
                print(f"{button.text}")
                cv2.putText(Lcd, f"{button.text}", (0,200), cv2.FONT_HERSHEY_TRIPLEX,1,(0,0,255),2)
                hoverButton = Button(None,"restart")

    if not isHovered:
        hoverButton = Button(None,"empty")
    ###


    cv2.imshow('Video',Lcd)
    #exit
    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break
    elif key == ord('c'):
        calibration_offset_yaw, calibration_offset_pitch = tracker.calibrate()
        print(f"[Calibrated] Offset Yaw: {calibration_offset_yaw}, Offset Pitch: {calibration_offset_pitch}")
    elif key == ord('t'):
        flag = tracker.toggle_mouse_control()
        print(f"[Mouse Control] {'Enabled' if flag else 'Disabled'}")
        time.sleep(0.3)  # debounce to prevent rapid toggling
tracker.stop()
cv2.destroyAllWindows()