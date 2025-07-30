import os
#https://developer.android.com/reference/android/view/KeyEvent.html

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
    https://gist.github.com/Pulimet/5013acf2cd5b28e55036c82c91bd56d8
    adb shell input keyevent 3 // Home btn
    adb shell input keyevent 4 // Back btn
    adb shell input keyevent 5 // Call
    adb shell input keyevent 6 // End call
    adb shell input keyevent 26  // Turn Android device ON and OFF. It will toggle device to on/off status.
    adb shell input keyevent 27 // Camera
    adb shell input keyevent 64 // Open browser
    adb shell input keyevent 66 // Enter
    adb shell input keyevent 67 // Delete (backspace)
    adb shell input keyevent 207 // Contacts
    adb shell input keyevent 220 / 221 // Brightness down/up
    """


if __name__ == "__main__":
    phone = Dalek()
    phone.pause()

