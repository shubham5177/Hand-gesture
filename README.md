# Gesture Volume Control

A Python-based application that allows you to control your system's volume using hand gestures detected via your webcam. This project uses computer vision and machine learning to track hand movements and translate them into volume adjustments.

## Features

- **Real-time Hand Tracking**: Uses MediaPipe to detect and track hand landmarks in real-time.
- **Gesture-Based Volume Control**: Adjust volume by pinching your thumb and index finger:
  - Pinch fingers close together to decrease volume
  - Spread fingers apart to increase volume
- **Visual Feedback**: Displays a volume bar and percentage on the video feed.
- **Cross-Platform Compatibility**: Works on Windows, macOS, and Linux (with appropriate volume control libraries).

## Requirements

- Python 3.7+
- Webcam
- Windows/macOS/Linux

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/gesture-volume-control.git
   cd gesture-volume-control
   ```

2. Create a virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Run the main application:
   ```bash
   python main.py
   ```

2. A window will open showing your webcam feed with hand tracking.

3. Position your hand in front of the camera and use the pinch gesture:
   - Bring your thumb and index finger close together to lower the volume
   - Move them apart to increase the volume

4. Press `ESC` to exit the application.

## How It Works

The application uses:
- **MediaPipe**: For detecting hand landmarks and tracking finger positions
- **OpenCV**: For capturing video from the webcam and displaying the interface
- **PyAutoGUI**: For simulating keyboard volume controls (fallback method)
- **PyCAW**: For direct Windows volume control (more precise)

The distance between the thumb tip and index finger tip is measured and mapped to volume levels. A delay mechanism prevents rapid volume changes for smoother control.

## Project Structure

- `main.py`: Main application entry point with volume control logic
- `hand_tracking.py`: Hand detection and landmark extraction class
- `utils.py`: Utility functions for distance calculation and value mapping
- `requirements.txt`: Python dependencies

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Troubleshooting

- **Camera not detected**: Ensure your webcam is connected and not being used by another application.
- **MediaPipe import error**: Try reinstalling MediaPipe: `pip install --upgrade --force-reinstall mediapipe`
- **Volume not changing**: Check that your system allows keyboard volume controls or ensure PyCAW is properly installed for Windows.

## Acknowledgments

- [MediaPipe](https://mediapipe.dev/) for hand tracking
- [OpenCV](https://opencv.org/) for computer vision
- [PyAutoGUI](https://pyautogui.readthedocs.io/) for keyboard simulation