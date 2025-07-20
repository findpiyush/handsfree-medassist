import os

class Dalek:
    def pause(self):
        os.system("adb shell input keyevent KEYCODE_MEDIA_PAUSE")
    def play(self):
        os.system("adb shell input keyevent KEYCODE_MEDIA_PLAY")

    def toggleAudio(self):
        os.system("adb shell input keyevent KEYCODE_MEDIA_PLAY_PAUSE")

    def skip(self):
        #os.system("adb shell input keyevent KEYCODE_MEDIA_NEXT")
        #os.system("adb shell am broadcast -a com.audible.application.prev")
        os.system("adb shell input keyevent 87")  # KEYCODE_MEDIA_NEXT
    
    def prev(self):
        #os.system("adb shell input keyevent KEYCODE_MEDIA_PREVIOUS")
        #os.system("adb shell am broadcast -a com.audible.application.prev")
        os.system("adb shell input keyevent 88")  # KEYCODE_MEDIA_PREVIOUS

    def rewind(self):
        #os.system("adb shell input keyevent KEYCODE_MEDIA_REWIND")
        os.system("adb shell input keyevent 89")  # KEYCODE_MEDIA_REWIND

    def forward(self):
        #os.system("adb shell input keyevent KEYCODE_MEDIA_FAST_FORWARD")
        os.system("adb shell input keyevent 90")  # KEYCODE_MEDIA_FAST_FORWARD


if __name__ == "__main__":
    phone = Dalek()
    phone.pause()

