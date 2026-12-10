\# 🪐 Orbis — Gesture-Controlled Particle Studio



An interactive 3D particle visualization application that combines computer vision, mathematical modelling and real-time hand gesture recognition to create an immersive, touch-free experience.



\## 🌟 Features



\- Real-time hand tracking using MediaPipe.

\- Interactive visualization of 3,000 particles.

\- Smooth transformation between Sphere and DNA structures.

\- Independently customizable DNA strand colours.

\- Gesture-controlled movement, rotation and scaling.

\- Pinch-triggered particle explosion and reconstruction.

\- Interactive colour picker and HEX colour input.

\- Manual, Gesture and Rainbow colour modes.

\- Optional webcam background.

\- Multithreaded camera processing.

\- Real-time FPS monitoring.

## 📸 Application Preview

### Sphere Mode
![Sphere Mode](assets/sphere.png)

### DNA Mode
![DNA Mode](assets/dna.png)

### Rainbow Mode
![Rainbow Mode](assets/rainbow.png)

## 🎥 Demo Video

[Watch Orbis in action](assets/demo.mp4)


\## 🛠️ Tech Stack



| Technology | Purpose |

|---|---|

| Python | Core application development |

| OpenCV | Real-time webcam processing |

| MediaPipe | Hand landmark detection |

| Pygame | Interactive graphics rendering |

| NumPy | Mathematical modelling and particle transformations |

| Threading | Concurrent camera processing |



\## 🧠 System Architecture



Webcam → OpenCV → MediaPipe Hand Tracking → Gesture Recognition → Particle Transformation → Pygame Rendering



The application captures hand movements through a webcam, extracts hand landmarks and translates gestures into real-time particle transformations.



\## 📐 Mathematical Concepts



\- Fibonacci sphere distribution

\- Parametric DNA double helix

\- 3D coordinate transformations

\- Perspective projection

\- Particle interpolation

\- Vectorized numerical computation

\- Particle motion and reconstruction



\## 🚀 Installation



\### 1. Clone the repository



```bash

git clone https://github.com/Shruti-K-A/Orbis-Gesture-Controlled-Particle-Studio.git

cd Orbis-Gesture-Controlled-Particle-Studio

```



\### 2. Create a virtual environment



```bash

python -m venv venv

```



\### 3. Activate the virtual environment



Windows:



```bash

venv\\Scripts\\activate

```



\### 4. Install dependencies



```bash

pip install -r requirements.txt

```



\### 5. Run the application



```bash

python main.py

```



\## 🎮 Controls



| Action | Control |

|---|---|

| Move and rotate particles | Hand movement |

| Resize structure | Two-hand movement |

| Particle explosion | Pinch, hold and release |

| Reconstruct particles | Automatic |

| Change structure | Sphere / DNA buttons |

| Customize colours | Colour picker |

| Change DNA strand colour | Strand selection |

| Rainbow effect | Rainbow mode |

| Toggle camera background | B |

| Reset | R |

| Exit | Esc |



\## 📁 Project Structure



```text

Orbis/

├── main.py

├── camera\_test.py

├── hand\_tracking.py

├── particles.py

├── requirements.txt

├── .gitignore

└── README.md

```



\## 💻 System Requirements



\- Python 3.10 recommended

\- Functional webcam

\- Display and keyboard

\- Windows environment tested

