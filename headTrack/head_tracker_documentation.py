
from head_tracker import HeadTracker
import cv2

tracker = HeadTracker(camera_index=1)

#set custom sensitivity if desired
# tracker.set_sensitivity(yaw_degrees=15, pitch_degrees=8)

print("Eye Tracker Demo")
print("----------------")
print("Press 'c' to calibrate (center your head and look at center of screen)")
print("Press 't' to toggle mouse control")
print("Press 'q' to quit")

tracker.run_loop()

#wont work
x, y = tracker.get_current_position()
print(f"Current gaze position: {x}, {y}")




############

"""
simple run:
from eye_tracker import EyeTracker
import cv2

tracker = EyeTracker(camera_index=1)

#for custom sensitivity
#tracker.set_sensitivity(yaw_degrees=15, pitch_degrees=8)

print("Eye Tracker Demo")
print("----------------")
print("Press 'c' to calibrate (center your head and look at center of screen)")
print("Press 't' to toggle mouse control")
print("Press 'q' to quit")

tracker.run_loop()
"""

"""
from eye_tracker import EyeTracker

# Create tracker instance
tracker = EyeTracker(camera_index=1)

# Start the tracker
tracker.start()

# Process frames in a loop
while True:
    frame, landmarks_frame = tracker.process_frame()
    
    # Display the frames
    cv2.imshow("Head Tracking", frame)
    cv2.imshow("Landmarks", landmarks_frame)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Clean up
tracker.stop()
# Toggle mouse control
tracker.toggle_mouse_control()  # Returns True if enabled, False if disabled
# Calibrate (center your head and look at the center of screen before calling)
tracker.calibrate()

"""

"""
#custom processing, access the processed frames directly:
#after tracker.process_frame()
main_frame = tracker.frame
landmarks_frame = tracker.landmarks_frame
"""
