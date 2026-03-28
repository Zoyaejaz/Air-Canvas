# 🎨 Air Canvas (Finger Drawing using Hand Gestures)

A computer vision project that allows you to draw on the screen using your finger in the air — no physical touch required!

Built using **OpenCV** and **MediaPipe (Tasks API)**, this project detects hand landmarks in real-time and lets you:

* Draw using your index finger
* Select colors using gestures
* Clear the canvas with a key press

---

## 🚀 Features

* ✋ Real-time hand tracking
* ☝️ Draw with index finger
* ✌️ Selection mode for color picking
* 🎨 Multiple color options (Red, Green, Blue, Yellow)
* 🧼 Clear canvas functionality
* 🖥️ Works with webcam

---

## 🛠️ Tech Stack

* Python 3.13
* OpenCV
* MediaPipe (Tasks API)
* NumPy

---

## 📂 Project Structure

```
Air-Canvas/
│
├── air_canvas_finger.py
├── hand_landmarker.task
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the repository

```
git clone https://github.com/your-username/air-canvas.git
cd air-canvas
```

### 2. Install dependencies

```
pip install opencv-python mediapipe numpy
```

### 3. Download the model file

Download the hand tracking model:

```
https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task
```

Place it in the project root directory.

---

## ▶️ Usage

Run the script:

```
python air_canvas_finger.py
```

---

## 🎯 Controls

| Gesture / Key            | Action         |
| ------------------------ | -------------- |
| ☝️ Index Finger Up       | Draw           |
| ✌️ Index + Middle Finger | Selection Mode |
| Move finger in top bar   | Change color   |
| `C` key                  | Clear canvas   |
| `Q` key                  | Quit           |

---

## 🧠 How It Works

* Uses MediaPipe Hand Landmarker to detect 21 hand landmarks
* Tracks index finger tip (landmark 8) for drawing
* Uses middle finger (landmark 12) to switch modes
* Draws lines on a separate canvas layer and merges it with webcam feed

---

## ⚠️ Note

* Ensure proper lighting for better hand detection
* Works best with a clear background
* Requires webcam access

---

## 🔥 Future Improvements

* 🎨 More colors & UI palette
* 🧽 Eraser mode
* 📏 Brush thickness control
* 💾 Save drawing feature
* 🤚 Multi-hand support

---

## 🤝 Contributing

Feel free to fork this repo and improve it. Pull requests are welcome!

---

## 📄 License

This project is open-source and available under the MIT License.

---

## ⭐ Support

If you like this project, give it a ⭐ on GitHub!

---
