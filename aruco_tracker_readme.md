# ArUco Marker Tracker

A simple computer vision application that tracks ArUco markers in real-time using OpenCV and calculates proportional control velocities for robotics applications.

## Features

- Real-time ArUco marker detection using camera feed
- Calculates center offset between marker and frame center
- Implements P-Controller for velocity commands
- Visual feedback with error vectors and velocity display
- Safety limits for maximum velocity output

## Requirements

```bash
pip install opencv-contrib-python numpy
```

## Usage

Run the script:

```bash
python aruco_tracker.py
```

- The camera feed will open in a new window
- Hold an ArUco marker (4x4_50 dictionary) in front of the camera
- Green dot = frame center
- Red dot = marker center
- Blue line = error vector
- Press `q` to quit

## Control Parameters

| Parameter | Default | Description |
|-----------|---------|-------------|
| `kP` | 0.005 | Proportional gain (controller sensitivity) |
| `MAX_VELOCITY` | 1.0 m/s | Maximum velocity limit for safety |

Adjust these values in the code based on your application requirements.

## Output

The system calculates two velocity commands:
- **v_x**: Forward/backward velocity (based on vertical error)
- **v_y**: Left/right velocity (based on horizontal error)

These values can be sent to a robot or drone for autonomous tracking.

## ArUco Marker Generation

Generate markers using:
```python
import cv2

aruco_dict = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_50)
marker_image = cv2.aruco.generateImageMarker(aruco_dict, 0, 200)
cv2.imwrite('marker_0.png', marker_image)
```

Or use online generators for the 4x4_50 dictionary.

## License

MIT License