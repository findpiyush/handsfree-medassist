from keyboard import Button
import pyautogui
from androidADB import contacts
from androidADB import Dalek
#additional: add buttons for brightness

phone=Dalek()


def create_screens():
    screen_width, screen_height = pyautogui.size()
    thick1 = 200
    offset = 10
    media_buttonsHor = [
        Button([0, 0], "decrease audio", [screen_width//2,thick1-50], "volumedown"), 
        Button([screen_width//2, 0], "increase audio", [screen_width,thick1-50],"volumeup"), 
        Button([0, 0+thick1 + offset-50], "prev", [screen_width//2,thick1]), 
        Button([screen_width//2, 0+thick1+offset-50], "skip ahead", [screen_width,thick1],"skip"),
        Button([0, screen_height-thick1-offset*2],"play/pause",[screen_width-thick1*2-offset+5,screen_height],"toggleAudio"),
        Button([screen_width-thick1*2 , screen_height-thick1-offset*2], "home", [screen_width,screen_height],"homeButton")
        ]
    media_buttonsVer =[
        Button([0,thick1*2+offset*2],"rewind",[thick1*2,thick1*2]), 
        Button([screen_width-thick1*2,thick1*2+offset*2],"forward",[thick1*2,thick1*2])
        ]
    media_buttonList = media_buttonsHor+media_buttonsVer

    # buttonsHor = [Button([0, 0], "play", [screen_width//2,thick]), Button([screen_width//2, 0], "pause", [screen_width,thick])]
    # buttonsVer =[Button([0,thick+100],"prev",[thick,screen_height-thick-150]), Button([screen_width-thick,thick+100],"skip ahead",[thick,screen_height-thick-150],"skip")]

    thick2 = 250
    buttonsTop = [
            Button([screen_width//2-((thick2*3)//2), 0], "CALL", [thick2*3,thick2])
    ]
    buttonsBottom = [
        Button([0,screen_height-thick2], "Spotify", [thick2*2,thick2],"open_app","spotify"),
        Button([screen_width//2-((thick2*2)//2), screen_height-thick2], "Youtube", [thick2*2,thick2],"open_app","youtube"),
        Button([screen_width-thick2*2,screen_height-thick2], "Audible", [thick2*2,thick2],"open_app","audible")

    ]
    homeScreen = buttonsTop+buttonsBottom

    thick3 = 200
    buttonsCallHor = [
        Button([0, 0], "call1", [screen_width//2,thick3],'call',contacts["call1"]), 
        Button([screen_width//2, 0], "call2", [screen_width,thick3],"call",contacts["call2"]),
        Button([screen_width//2, screen_height-thick3 ], "home", [screen_width,thick3])
    ]

    buttonsCallVer=[
        Button([0,thick3+100],"call3",[thick3,screen_height-thick3*2],"call",contacts["call3"]), 
        Button([screen_width-thick3,thick3+100],"call4",[thick3,screen_height-thick3*2],"call",contacts["call4"])
    ]
    callScreen = buttonsCallHor + buttonsCallVer
    screens = {
        "call" : callScreen,
        "home" : homeScreen,
        "mediaPlayer" : media_buttonList
    }
    
    return screens 