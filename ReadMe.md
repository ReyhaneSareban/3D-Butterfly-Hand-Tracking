# 3D Butterfly Hand Tracking

A real-time 3D butterfly controlled by hand movements using Python and computer vision.

This project uses MediaPipe to track hand movements and OpenCV to capture live webcam frames. A 3D butterfly is rendered using Panda3D and follows the position of your index finger.

The butterfly also responds to hand gestures:
- **Movement:** Follows your index finger.
- **Scaling:** Changes size based on the distance between your thumb and index finger.
- **Rotation:** Rotates according to your hand orientation.
- **Manual Control:** Supports mouse dragging to rotate the 3D model.

The project combines real-time hand tracking, gesture recognition, and 3D rendering to create an interactive computer vision experience.

## Technologies

Python, OpenCV, MediaPipe, Panda3D