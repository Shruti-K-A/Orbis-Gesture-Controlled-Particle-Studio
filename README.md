# 🪐 Orbis — Gesture-Controlled Particle Studio

Orbis is an interactive 3D particle visualization project that lets users control digital particles using their hands, without touching a mouse or keyboard.

I built this project to explore computer vision, mathematical modelling and human-computer interaction. What started as a simple particle sphere gradually evolved into a gesture-controlled visualization studio with customizable colours and DNA transformations.

## ✨ Features

- Real-time hand tracking
- Interactive 3,000-particle visualization
- Smooth transformation between Sphere and DNA
- Customizable DNA strand colours
- Hand-controlled movement, rotation and resizing
- Particle explosion and automatic reconstruction
- Manual, Gesture and Rainbow colour modes
- Interactive colour picker
- Optional webcam background
- Real-time FPS monitoring

## Application Preview

### Sphere Mode

A 3D particle sphere that responds to real-time hand movements, allowing users to move, rotate and resize the structure.

![Sphere Mode](Sphere.webp)

### DNA Mode

The particles transform into a DNA double helix with customizable strand colours and gesture-controlled movement.

![DNA Mode](Dna.webp)

## 🎥 Demo Video

Watch Orbis in action, demonstrating real-time hand tracking, particle transformations, DNA visualization and interactive colour effects.

[▶ Watch the Orbis Demo](Demovideo.mp4)

## Performance

During testing on my laptop, Orbis achieved:

| Visualization | Particles | Observed FPS |
|---|---:|---:|
| Sphere | 3,000 | 43 |
| DNA | 3,000 | 50 |

Camera processing and particle rendering were optimized to improve the overall responsiveness of the application.


## How It Works

The webcam captures hand movements, and MediaPipe identifies hand landmarks. These landmarks are used to recognize gestures and control the position, rotation and size of the particles.

NumPy handles the mathematical transformations, while Pygame renders the particles on the screen.

## Mathematical Concepts

- Fibonacci sphere distribution
- Parametric DNA double helix
- 3D coordinate transformations
- Perspective projection
- Particle interpolation
- Vectorized computation

## 🚀 Getting Started

### Clone the repository

```bash
git clone https://github.com/Shruti-K-A/Orbis-Gesture-Controlled-Particle-Studio.git
cd Orbis-Gesture-Controlled-Particle-Studio
```

### Create a virtual environment

```bash
python -m venv venv
```

### Activate the environment (Windows)

```cmd
venv\Scripts\activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run Orbis

```bash
python main.py
```

## 🎮 Controls

| Action | Control |
|---|---|
| Move and rotate | Hand movement |
| Resize | Two-hand movement |
| Particle explosion | Pinch gesture |
| Reconstruct particles | Automatic |
| Switch structure | Sphere / DNA |
| Change colours | Colour picker |
| Rainbow effect | Rainbow mode |
| Toggle webcam background | B |
| Reset | R |
| Exit | Esc |

## 📁 Project Structure

```text
Orbis/
├── main.py
├── camera_test.py
├── hand_tracking.py
├── particles.py
├── requirements.txt
├── .gitignore
└── README.md
```

## What I Learned

Building Orbis helped me gain practical experience in:

- Real-time computer vision and gesture recognition
- Mathematical modelling of 3D structures
- Integrating multiple Python libraries
- Optimizing real-time rendering
- Debugging camera and dependency issues
- Designing interactive user experiences

## Future Improvements

- More particle shapes
- Gesture-based shape switching
- Audio-reactive visualizations
- GPU-accelerated rendering

## System Requirements

- Python 3.10 recommended
- Functional webcam
- Windows (tested platform)

## Developer

**Shruti K A**

Electronics and Communication Engineering Student

[GitHub Profile](https://github.com/Shruti-K-A)

---

Built out of curiosity, creativity and a desire to explore new ways of interacting with technology.
