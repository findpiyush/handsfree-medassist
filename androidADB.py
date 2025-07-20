import os

while True:
    command = input("Enter ur command: ")

    if (command == "pause" or command == "play"):
        os.system("adb shell input keyevent KEYCODE_MEDIA_PLAY_PAUSE")

    if(command=="skip"):
        #os.system("adb shell input keyevent KEYCODE_MEDIA_NEXT")
        #os.system("adb shell am broadcast -a com.audible.application.prev")
        os.system("adb shell input keyevent 87")  # KEYCODE_MEDIA_NEXT

    if(command=="prev"):
        #os.system("adb shell input keyevent KEYCODE_MEDIA_PREVIOUS")
        #os.system("adb shell am broadcast -a com.audible.application.prev")
        os.system("adb shell input keyevent 88")  # KEYCODE_MEDIA_PREVIOUS

    if(command=="rewind"):
        #os.system("adb shell input keyevent KEYCODE_MEDIA_REWIND")
        os.system("adb shell input keyevent 89")  # KEYCODE_MEDIA_REWIND

    if(command=="forward"):
        #os.system("adb shell input keyevent KEYCODE_MEDIA_FAST_FORWARD")
        os.system("adb shell input keyevent 90")  # KEYCODE_MEDIA_FAST_FORWARD

