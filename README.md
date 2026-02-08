# Virtual Air Writing Using Computer Vision

Draw in the air using hand gestures detected by your webcam!

## Features
- ✍️ Draw with index finger
- 🧹 Erase with two fingers (index + middle)
- 🎨 Real-time hand tracking
- 📹 Live camera feed with drawing overlay

## Installation

```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install opencv-python mediapipe numpy
```

## Usage

Run the application:
```bash
python air_writing.py
```

### Controls
- **Draw Mode**: Raise only your index finger
- **Erase Mode**: Raise index and middle finger together
- **Exit**: Press ESC key

## How It Works
1. MediaPipe detects hand landmarks in real-time
2. Finger positions are tracked using 21 hand keypoints
3. Index finger tip draws on a virtual canvas
4. Canvas is overlaid on the camera feed

## Requirements
- Python 3.7+
- Webcam
- Good lighting for better hand detection
