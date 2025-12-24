import cv2

# Setup ArUco detector
aruco_dict = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_50)
parameters = cv2.aruco.DetectorParameters()
detector = cv2.aruco.ArucoDetector(aruco_dict, parameters)

# Initialize camera
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Could not open video device.")
    exit()

# Get frame dimensions and center
frame_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
frame_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
frame_center_x = frame_width // 2
frame_center_y = frame_height // 2

# Control parameters
kP = 0.005  # Proportional gain
MAX_VELOCITY = 1.0  # Maximum velocity in m/s

print(f"Frame size: {frame_width}x{frame_height}")
print(f"Frame center: ({frame_center_x}, {frame_center_y})")
print(f"Control gain kP: {kP}, Max velocity: {MAX_VELOCITY} m/s")

while True:
    ret, frame = cap.read()
    if not ret:
        print("Error: Can't receive frame. Exiting ...")
        break
    
    frame = cv2.flip(frame, 1)  # Mirror image
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    corners, ids, rejectedImgPoints = detector.detectMarkers(gray)
    
    # Draw frame center
    cv2.circle(frame, (frame_center_x, frame_center_y), 5, (0, 255, 0), -1)
    
    if ids is not None:
        print("Detected marker IDs:", ids)
        cv2.aruco.drawDetectedMarkers(frame, corners, ids)
        
        # Calculate marker center
        first_marker_corners = corners[0][0]
        marker_center_x = int(first_marker_corners[:, 0].mean())
        marker_center_y = int(first_marker_corners[:, 1].mean())
        
        # Calculate error (offset from frame center)
        error_x = marker_center_x - frame_center_x
        error_y = marker_center_y - frame_center_y
        
        # P-Controller: calculate target velocities
        v_x = error_y * kP  # Forward velocity
        v_y = error_x * kP  # Right velocity
        
        # Clamp velocities to safety limits
        v_x = max(-MAX_VELOCITY, min(MAX_VELOCITY, v_x))
        v_y = max(-MAX_VELOCITY, min(MAX_VELOCITY, v_y))
        
        print(f"Marker center: ({marker_center_x}, {marker_center_y}) | "
              f"Error: ({error_x}, {error_y}) | "
              f"Target Velocity: X={v_x:.3f} m/s, Y={v_y:.3f} m/s")
        
        # Visualization
        cv2.circle(frame, (marker_center_x, marker_center_y), 5, (0, 0, 255), -1)
        cv2.line(frame, (frame_center_x, frame_center_y), 
                 (marker_center_x, marker_center_y), (255, 0, 0), 2)
        cv2.putText(frame, f"Error: ({error_x}, {error_y})", (10, 30), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        cv2.putText(frame, f"Vel X: {v_x:.3f} m/s", (10, 60), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        cv2.putText(frame, f"Vel Y: {v_y:.3f} m/s", (10, 90), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
    
    cv2.imshow('frame', frame)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()