import cv2
class Button():
    def __init__(self,pos,text,size=[500,200]):
        self.pos = pos
        self.text = text
        self.size = size

    def draw(self,img,color):
        x,y = self.pos
        w,h = self.size
        cv2.rectangle(img, self.pos, (x+w, y+h),color, cv2.FILLED)
        cv2.putText(img, self.text, (x+125,y+100), cv2.FONT_HERSHEY_PLAIN,5,(255,255,255),5)
        
        return img
    
    def drawAll(self, img, buttons):
        for button in buttons:
            x, y = button.pos
            w, h = button.size
            cv2.rectangle(img, button.pos, (x + w, y + h), (255, 255, 0), cv2.FILLED)
            cv2.putText(img, button.text, (x + 20, y + 100), cv2.FONT_HERSHEY_PLAIN, 5, (255, 255, 255), 5)
        return img
