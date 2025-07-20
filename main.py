from keyboard import Button
import cv2


capture = cv2.VideoCapture(1);

#play = Button([400, 0], "play")
buttonList = [Button([400, 0], "play"), Button([400, 500], "pause"), Button([0,200],"prev",[200,400]), Button([1050,200],"next",[200,400])]


while True:
    isTrue, img = capture.read()
    img = buttonList[0].drawAll(img,buttonList)
    cv2.imshow('Video' , img)

    #check if mouse in button region
    


    if cv2.waitKey(20) & 0xFF==ord('d'):
        break

capture.release()
cv2.destroyAllWindows()