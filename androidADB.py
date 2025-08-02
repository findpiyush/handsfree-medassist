import os
#https://developer.android.com/reference/android/view/KeyEvent.html

apps = {
    "spotify": "com.spotify.music",
    "audible": "com.audible.application",
    "youtube": "com.google.android.youtube"
}


class Dalek:
    def __init__(self):
        os.system("adb devices")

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

    """
    yet to test
    
    """
    def home(self):
        os.system("adb shell input keyevent 3")
    def back(self):
        os.system("adb shell input keyevent 4")
    def bright(self):
        os.system("adb shell input keyevent 220")
        os.system("adb shell input keyevent 220")
        os.system("adb shell input keyevent 220")
    def dim(self):
        os.system("adb shell input keyevent 221")
        os.system("adb shell input keyevent 221")
        os.system("adb shell input keyevent 221")
    def call(self,number):
        os.system(f'adb shell am start -a android.intent.action.CALL -d tel:{number}')
    def volumeup(self):
        os.system("adb shell input keyevent 24")
        os.system("adb shell input keyevent 24")
    def volumedown(self):
        os.system("adb shell input keyevent 25")
        os.system("adb shell input keyevent 25")
    def open_app(self, app_name):
        app = apps.get(app_name)
        os.system(f"adb shell monkey -p {app} -c android.intent.category.LAUNCHER 1")



if __name__ == "__main__":
    phone = Dalek()
    phone.pause()
    phone.play()
    phone.toggleAudio()
    phone.skip()
    phone.prev()
    phone.bright()
    phone.dim()
    phone.forward()
    phone.rewind()
    phone.back()
    phone.home()
    phone.call(1234567890)
    phone.open_app("spotify")

