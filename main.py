from keyboard import Button
import cv2
from head_tracker import HeadTracker
import time
import pyautogui
from androidADB import Dalek
isDebug = True
#work on: adapt the keyboard logic in mouseTrack.py here

hoverTime = 3
hoverButton = Button(None,"init")
isHovered = False


phone = Dalek()

tracker = HeadTracker(camera_index=1)
tracker.start()
sw, sh = pyautogui.size()

buttonList = [Button([400, 0], "play"), Button([400, 550], "pause"), Button([0,200],"prev",[200,400]), Button([1050,200],"next",[200,400])]
if not isDebug:
    cv2.namedWindow('webcam', cv2.WINDOW_NORMAL)
    cv2.setWindowProperty('webcam',cv2.WND_PROP_FULLSCREEN,cv2.WINDOW_FULLSCREEN)
else:
    pass

while True:
    img,landmarks_frame,main_frame,isTrue = tracker.process_frame()
    if main_frame is None:
        continue
    
    view = landmarks_frame
    
    if(isDebug):
        x,y = pyautogui.position()
    else:
        x ,y = tracker.get_current_position()
        if isTrue:
            view = cv2.resize(view,(sw,sh))

    cv2.putText(view, f"{x},{y}", (0,100), cv2.FONT_HERSHEY_TRIPLEX, 1, (255,0,0), 2)
    view = buttonList[0].drawAll(view,buttonList)
    
    #check if mouse in button region
    isHovered = False
    for button in buttonList:
        button_x,button_y = button.pos
        button_width,button_height = button.size
        
        if button_x < x < button_x + button_width and button_y < y < button_y+button_height:
            isHovered = True
            
            if(button!=hoverButton):
                startTime = time.time()
                hoverButton = button
            
            button.draw(view,(100,100,100))
            elapsedTime = time.time() - startTime
            cv2.putText(view, f"{elapsedTime:0.2f}", (0,150), cv2.FONT_HERSHEY_TRIPLEX,1,(0,255,0),2)
            if(elapsedTime>3):
                try:
                    getattr(phone, button.text)()
                except Exception as e:
                    print(f"{e}")
                print(f"{button.text}")
                hoverButton = Button(None,"restart")

    if not isHovered:
        hoverButton = Button(None,"empty")
    ###
        
    if(isDebug):
        cv2.imshow('Video' , view)
    else:
        cv2.imshow('webcam',view)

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