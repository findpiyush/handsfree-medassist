from head_tracker import HeadTracker
import cv2
import time

tracker = HeadTracker(camera_index=1)
tracker.start()

while True:
    # Process frame
    tracker.process_frame()
    
    # Get the processed frames
    main_frame = tracker.frame
    landmarks_frame = tracker.landmarks_frame
    
    if main_frame is None:
        continue
    
    # get coods
    x, y = tracker.get_current_position()
    cv2.putText(main_frame, f"Position: ({x}, {y})", (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
    
    # combined view
    combined = cv2.hconcat([main_frame, landmarks_frame])
    cv2.imshow("Custom Eye Tracker View", combined)
    

    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break
    elif key == ord('c'):
        calibration_offset_yaw, calibration_offset_pitch = tracker.calibrate()
        print(f"[Calibrated] Offset Yaw: {calibration_offset_yaw}, Offset Pitch: {calibration_offset_pitch}")
    elif key == ord('t'):
        flag = tracker.toggle_mouse_control()
        print(f"[Mouse Control] {'Enabled' if flag else 'Disabled'}")
        time.sleep(0.3)  # debounce to prevent rapid toggling


tracker.stop()