## What?

Allows you to control your phone's media player and make calls using your head movements. Sprained your wrist? Call a loved one, watch or listen to podcasts, audiobooks, YouTube videos, music or meditate peacefully while you are going through physio

#### Description

This project enables users to control key smartphone functions media playback, volume, and call operations using only head movements. It will be useful for people with limited hand mobility, providing a hands free way to interact with their phones using only head gestures captured via a webcam. It uses facial landmark tracking to convert head movements into Android media controls. The solution aims to improve digital accessibility with a very low learning curve.

## Why?

Losing the ability to do basic tasks even for a short time can make people feel frustrated, helpless, or anxious. This emotional stress can even slow down their physical recovery. The project aims to help not just with controlling the phone, but also with improving the user’s mental well being. It gives them back some control and independence. Feeling more in control can boost their mood, hopefully increase motivation, and help them heal faster.

## Implementation

#### Control Media being played on the device

https://github.com/findpiyush/handsfree-medassist/tree/main/readme/headtrack_mediacontrol.mp4

#### Calling predefined person (caretaker/loved one)

https://github.com/findpiyush/handsfree-medassist/tree/main/readme/headtrack_call1.mp4

### Home Screen

![homeScreen](readme/homescreen.png)

- Layout: 4 large buttons. "CALL" at the top centre; three app launchers (Spotify, YouTube, Audible) at the bottom.
- Testing helper: top-left displays mouse coordinates during development.
- Interaction: buttons are blue when idle and turn red on hover.
- Activation: 3-second hover timer **(configurable)** prevents accidental activations before sending the ADB command.

### Media Control Screen

![Media control screen](readme/mediacontrolscreen.png)

- Top row: decrease / increase volume
- Second row: previous / next track
- Center: rewind / forward
- Bottom: play/pause and home
- (extreme right of screen is mirroring the phone display)

### Call Screen

![Call screen1](readme/callscreen1.png) <br>![Call screen 2](readme/callscreen2.png)

- Layout: four contact buttons in a grid with a "home" button at the bottom-right.
- Action: each contact button issues an ADB command to start the call for a predefined contact.
- Safety: 3-second hover activation prevents accidental calls.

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

## Architecture

![architecture diag](readme/architecture.png)

## Analysis

The overall time complexity of the system per frame can be expressed as:

$$
T(n) = O\bigl(F + B + W \times H + C\bigr)
$$

where:

- $F$ = number of facial landmarks (468 in MediaPipe Face Mesh)
- $B$ = number of buttons on screen
- $W \times H$ = screen resolution (dominant factor)
- $C$ = ADB command execution time

In the best case (single well-lit face, $\leq 4$ buttons) the system achieved about 45–60 frames per second (FPS). In the worst case (multiple faces, poor lighting, $\geq 8$ buttons, 4K display) performance can drop to 15–30 FPS. On average we observed roughly 30–45 FPS.

![alt text](readme/image.png)
The buttons creation and display system has complexity of $O(B)$. Could use spatial indexing to reduce the lookup to $O(\log B)$.

## Research papers

- [A study of Eye-tracking properties utilizing Tobii Eye Tracker 5](https://www.biorxiv.org/content/10.1101/2022.09.02.506255v1.full)
  Looks at how eye and head movements can be used to control images on a screen, showing how gaze and blinking could help create hands free systems for people with mobility challenges.

- [Depression Phenotypes in Spinal Cord Injury and Impact on Post-Injury Healthcare Utilization and Cost](https://pmc.ncbi.nlm.nih.gov/articles/PMC11533263/)
  Shows how motor impairment increases risk of depression and healthcare use, emphasizing the value of restoring user independence.

- [MediaPipe Hands: On-device Real-time Hand Tracking](https://arxiv.org/abs/2006.10214)
  Describes a fast and lightweight hand tracking system that works well on low power devices, making it useful for adding hand gesture control to real time applications

- [Motion Regularization for Model-Based Head Tracking](https://d1wqtxts1xzle7.cloudfront.net/38034999/basu96a-libre.pdf)
  Chosen for its detailed approach to stabilizing head pose estimation over time, relevant for improving gesture accuracy and avoiding false triggers.

## Acknowledgement

- [JEOresearch EyeTracker](https://github.com/JEOresearch/EyeTracker/tree/main/HeadTracker)
- https://youtu.be/-lmc2-podgQ?si=pXdgAkeuZupgqfpl
- https://youtu.be/HLkyORh7vKk?si=u7HsDNa-GU2I_jGk
- https://youtu.be/jzXZVFqEE2I?si=nq32AOekhFcMgUpU
- https://youtu.be/nrMYlBQnO7w?si=V30hcsw4_-M0E5N7
- https://gist.github.com/Pulimet/5013acf2cd5b28e55036c82c91bd56d8

  > Also thank you [@evanferrao](https://github.com/evanferrao) for helping me with git issues
