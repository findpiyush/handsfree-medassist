from keyboard import Button
import cv2
from head_tracker import HeadTracker
import time
import pyautogui
from androidADB import Dalek
from stopwatch import Stopwatch

hoverTime = 3
hoverButton = None
clock = Stopwatch()

phone = Dalek()
capture = cv2.VideoCapture(1);
tracker = HeadTracker()
tracker.start()
sw, sh = pyautogui.size()

#play = Button([400, 0], "play")
buttonList = [Button([400, 0], "play"), Button([400, 550], "pause"), Button([0,200],"prev",[200,400]), Button([1050,200],"next",[200,400])]


while True:
    tracker.process_frame()
    img = tracker.img
    landmarks_frame = tracker.landmarks_frame
    main_frame = tracker.frame

    if main_frame is None:
        continue

    x ,y = tracker.get_current_position()
    view = main_frame

    cv2.putText(view, f"{x},{y}", (0,100), cv2.FONT_HERSHEY_TRIPLEX, 1, (255,0,0), 2)
    view = buttonList[0].drawAll(view,buttonList)
    
    
    #check if mouse in button region
    #work on: timer resumes when you unhover and hover on same button
    #what works: hovering on new button resets timer; 1pt for piyush 5pts for sleep deprivation
    for button in buttonList:
        bx,by = button.pos
        bW,bH = button.size
        
        if bx < x < bx + bW and by < y < by+bH:
            if button != hoverButton:
                startTime = time.time()
                hoverButton = button
                
            button.draw(view,(0,0,255))
            elapsedTime = time.time() - startTime
            cv2.putText(view, f"{elapsedTime:0.2f}", (0,150), cv2.FONT_HERSHEY_TRIPLEX,1,(0,255,0),2)
            if(elapsedTime>3):
                getattr(phone, button.text)()
                print(f"{button.text}")
                hoverButton = None  
                

    cv2.imshow('Video' , view)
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

capture.release()
cv2.destroyAllWindows()