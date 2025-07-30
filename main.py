from keyboard import Button
import cv2
from head_tracker import HeadTracker
import time
import pyautogui
from androidADB import Dalek
#from extinct.stopwatch import Stopwatch

hoverTime = 3
hoverButton = Button(None,"init")
isHovered = False
#clock = Stopwatch()

phone = Dalek()
#capture = cv2.VideoCapture(0);
tracker = HeadTracker(camera_index=1)
tracker.start()
sw, sh = pyautogui.size()

#play = Button([400, 0], "play")
buttonList = [Button([400, 0], "play"), Button([400, 550], "pause"), Button([0,200],"prev",[200,400]), Button([1050,200],"next",[200,400])]

choice = 1
while True:
    tracker.process_frame()
    img = tracker.img
    landmarks_frame = tracker.landmarks_frame
    main_frame = tracker.frame

    if main_frame is None:
        continue

    
    if(choice==1):
        x,y = pyautogui.position()
    else:
        x ,y = tracker.get_current_position()
    
    view = main_frame

    cv2.putText(view, f"{x},{y}", (0,100), cv2.FONT_HERSHEY_TRIPLEX, 1, (255,0,0), 2)
    view = buttonList[0].drawAll(view,buttonList)
    
    
    #check if mouse in button region
    #fixed: timer would continue in the backround when you unhover and hover on same button
    isHovered = False
    for button in buttonList:
        bx,by = button.pos
        bW,bH = button.size
        #print(f"not on button, hover button{hoverButton.text}")
        
        if bx < x < bx + bW and by < y < by+bH:
            isHovered = True
            #print(f"on button{button.text} hover button{hoverButton.text}")
            if(button!=hoverButton):
                startTime = time.time()
                hoverButton = button
            
            button.draw(view,(0,0,255))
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

#capture.release()
tracker.stop()
cv2.destroyAllWindows()