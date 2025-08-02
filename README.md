
Control your phone's media player using head movements.

## What?
Allows you to control your phone's media player using your head movements.

## Why?
Sprained your wrist? Watch or listen to podcasts, audiobooks, YouTube videos, music or meditate peacefully while you are going through physio

## How to Run
1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

2. Setup:
   - u may need to install ADB
   - make sure developer mode is enabled on your Android device
   - ensure `isDebug` is set to `False` in `main.py`
   - while u are at it choose how the webcam output looks 
   ```python
        view = img # default webcam view
        view = landmarks_frame # EDM vibes
        view = main_frame # cool 3d cuboid wiyth dots and lines on your face
    ```
   

3. Run the application:
   ```
   python main.py
   ```

4. Controls:
   - press `c` to calibrate
   - press `q` to exit
   - press `t` to enable mouse control

## Acknowledgement
- [JEOresearch EyeTracker](https://github.com/JEOresearch/EyeTracker/tree/main/HeadTracker)
- https://youtu.be/-lmc2-podgQ?si=pXdgAkeuZupgqfpl
- https://youtu.be/HLkyORh7vKk?si=u7HsDNa-GU2I_jGk
- https://youtu.be/jzXZVFqEE2I?si=nq32AOekhFcMgUpU
- https://youtu.be/nrMYlBQnO7w?si=V30hcsw4_-M0E5N7
- https://gist.github.com/Pulimet/5013acf2cd5b28e55036c82c91bd56d8

