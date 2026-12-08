# Hand & Face Tracking Vision Controller

A real-time computer vision application built with Python, OpenCV, MediaPipe, and `face_recognition`. It combines hand gesture controls, 3D wireframe rendering, privacy face pixelation, and automatic face registration/recognition into a single interactive webcam feed.

## Features

* **Hand Gesture Controls:**
  * **Volume Control:** Pinch your thumb and index finger together or apart to adjust macOS system output volume in real time.
  * **Gesture Image Popups:** Trigger contextual popup images (`image.jpg`, `image1.jpg`, `image2.jpg`, `image3.jpg`) based on specific finger combinations.
  * **3D Interactive Wireframe Sphere:** Renders a 3D perspective sphere anchored to your palm that rotates and scales dynamically with your hand orientation and pinch distance.
  * **Landmark Overlay Toggle:** Switch between displaying fingertip names (`Thumb`, `Index`, etc.) or raw MediaPipe landmark IDs (`0`–`20`).

* **Face Mesh & Privacy:**
  * **Iris & Face Mesh Tracking:** Draws detailed MediaPipe FaceMesh iris landmarks.
  * **Live Face Pixelation (Censor Mode):** Automatically calculates bounding boxes (including forehead padding) to pixelate detected faces in real time.

* **Asynchronous Face Recognition & Auto-Registration:**
  * Runs face detection and encoding in a background thread so the video feed stays responsive.
  * Automatically registers unknown faces as `Person_X` after being visible for 10 seconds, saving both their facial encoding (`faces/encodings.pkl`) and a snapshot (`faces/Person_X.jpg`).
  * Supports live renaming of registered people directly from the console.

## Requirements

* **OS:** macOS (required for `osascript` system volume control; all other features are cross-platform)
* **Python:** 3.10+ (required for `match` / `case` structural pattern matching)
* **Webcam**

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Roses097/computer_vision.git
   cd computer_vision
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install opencv-python mediapipe numpy face_recognition
   ```
   > **Note for macOS (Apple Silicon):** `face_recognition` requires `dlib` and `cmake`. If you encounter build errors, install CMake first via Homebrew (`brew install cmake`) before running `pip install face_recognition`.

## Local Assets Setup (Optional)

Since this repository only tracks the Python source code, if you want to use **Image Gesture Mode (`i`)**, place four `.jpg` images in the root directory alongside `main.py`:

```text
computer_vision/
├── main.py                # Main application script
├── faces/                 # Auto-created locally at runtime for encodings.pkl & snapshots
├── image.jpg              # (User-provided) Popup image for Index + Middle fingers up
├── erm.jpg                # (User-provided) Popup image for Index finger up
├── sir.jpg                # (User-provided) Popup image for Middle finger up
└── smiley.jpg             # (User-provided) Popup image for Thumb up
```

## Usage & Keyboard Controls

Run the application:
```bash
python main.py
```

While the webcam window is focused, press the following keys to toggle modes:

| Key | Mode | Description |
| :--- | :--- | :--- |
| **`t`** | Text Display Mode | Toggle between fingertip names and raw landmark indices (`0–20`) |
| **`i`** | Image Gesture Mode | Toggle popup images triggered by finger combinations |
| **`v`** | Volume Mode | Toggle pinch-to-control macOS system volume |
| **`ù`** | 3D Sphere Mode | Toggle the 3D hand-tracked wireframe sphere |
| **`c`** | Cover Face Mode | Toggle face pixelation (censor) and iris landmark drawing |
| **`s`** | Square Face Mode | Toggle bounding boxes and recognized names around faces |
| **`d`** | Detect Face Mode | Toggle background face recognition & auto-registration |
| **`r`** | Rename Face | List registered faces in the terminal and rename an entry |
| **`q`** | Quit | Release the webcam and close all windows |

## Gesture Reference (Image Mode)

When **Image Mode (`i`)** is active, hold up the following finger states (`[Thumb, Index, Middle, Ring, Pinky]`):

* `[x, 1, 1, 0, 0]` — Displays `image.jpg`
* `[x, 1, 0, 0, 0]` — Displays `image1.jpg`
* `[x, 0, 1, 0, 0]` — Displays `image2.jpg`
* `[1, 0, 0, 0, 0]` — Displays `image3.jpg`
* *Any other gesture* — Closes the popup window

## Notes & Privacy

* **Camera Permissions:** On macOS, ensure your Terminal or IDE (e.g., VS Code, iTerm2) has Camera access enabled under **System Settings > Privacy & Security > Camera**.
* **Biometric Privacy:** The `faces/` directory and `encodings.pkl` are generated locally at runtime and should remain excluded via `.gitignore` so personal face data is not pushed to GitHub.
