import cv2
class Button():
    def __init__(self,pos,text,size=[500,200],command = None,param = None):
        self.pos = pos
        self.text = text
        self.param = param
        if command==None:
            self.command = text
        else:
            self.command = command
        self.size = size
        self.textOrigin_x = 20 #125
        self.textOrigin_y = 100

    def draw(self,img,color):
        x,y = self.pos
        w,h = self.size
        cv2.rectangle(img, self.pos, (x+w, y+h),color, cv2.FILLED)
        cv2.putText(img, self.text, (x+ self.textOrigin_x , y+self.textOrigin_y), cv2.FONT_HERSHEY_PLAIN,5,(255,255,255),5)
        
        return img
    
    def drawAll(self, img, buttons):
        for button in buttons:
            x, y = button.pos
            w, h = button.size
            cv2.rectangle(img, button.pos, (x + w, y + h), (255, 255, 0), cv2.FILLED)
            cv2.putText(img, button.text, (x + self.textOrigin_x, y + self.textOrigin_y), cv2.FONT_HERSHEY_PLAIN, 5, (255, 255, 255), 5)
        return img
