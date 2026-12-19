> **What if the best game controller was the one you were born with? 🖐️**

# 🎯 Catch the Circle — Turning Human Motion into Gameplay

**Computer Vision · Real-Time Hand Tracking · Interactive Game Development**

**Developer portfolio:** Alaa Eshfaq Shuftai

## 💡 What if your hand became the controller?
<img width="1024" height="1536" alt="5bab635e-f523-444e-912c-dda6c0ce8064" src="https://github.com/user-attachments/assets/4b9acfd9-a869-4b38-9577-0b36cf48b347" />


Catch the Circle explores a different way to interact with computers: using natural hand movements instead of a conventional controller. A webcam captures the player, a hand tracker locates the index fingertip, and a game loop transforms its position into an interactive challenge.

The objective is simple: catch as many randomly positioned circles as possible before the 30-second timer expires.

## 👁️ From human motion to digital action

```text
Webcam capture
    ↓
Mirrored video frame
    ↓
Hand detection and landmark tracking
    ↓
Index fingertip coordinates
    ↓
Distance-based collision detection
    ↓
Score update + new target + visual feedback
```

## 🧠 The intelligence behind the interaction

The project uses CVZone's HandDetector, backed by MediaPipe, to track one hand in real time. Rather than training a new vision model, it integrates an existing hand-tracking solution into a custom game engine.

The index fingertip (landmark 8) acts as a virtual pointer. The game calculates the distance between that point and the target center. A hit is registered when the distance is no greater than the circle radius.

This turns a computer vision prediction into an actionable interaction using simple spatial mathematics.

## 🕹️ What makes it a game?
<img width="579" height="184" alt="لقطة شاشة 2026-12-19 060000" src="https://github.com/user-attachments/assets/8ce50577-f682-4ea2-b9db-fa36e4baa4a5" />


- **Live interaction:** webcam frames are processed continuously and mirrored for intuitive movement.
- **Randomized targets:** each successful hit generates a new circle within the configured frame boundaries.
- **Instant feedback:** a successful hit changes the target color and increases the score.
- **Time pressure:** a countdown creates a short reaction-based challenge.
- **Game state management:** start, active play, game over, restart and exit are handled in the main loop.

## 🛠️ Technical work showcased

| Skill | Application |
| --- | --- |
| Computer Vision | Webcam capture and live frame processing |
| Hand Tracking | Hand landmarks and fingertip localization |
| Spatial Computing | Distance-based hit detection in 2D image coordinates |
| Game Logic | Random target generation, scoring and countdown |
| Human–Computer Interaction | Touch-free target selection and visual feedback |
| Python Development | Functions, conditional logic, loops and resource cleanup |

## ⚙️ Technology stack

- Python
- OpenCV — video capture, rendering and keyboard input
- CVZone / MediaPipe — hand detection and landmark tracking
- Python `random` and `time` — target placement and timing

## 🚀 Run the game

Use a local Python environment with a webcam, camera permission and a graphical desktop. Install compatible versions of the dependencies:

```bash
pip install opencv-python cvzone mediapipe
python game.py
```

The script uses camera index `0` by default. Dependency versions are not pinned in the supplied source.

| Key | Action |
| --- | --- |
| `S` (lowercase `s`) | Start the game |
| `R` (lowercase `r`) | Restart after game over |
| `Q` (lowercase `q`) | Quit |

Move your index fingertip over the green target to score. No physical screen contact is required.

## 🔮 Beyond the prototype

Potential extensions include adaptive difficulty, gesture-based start and restart, improved handling of different camera resolutions, and stricter collision timing at the end of a round. These are future improvements, not implemented features.

The current prototype uses a single hand and 2D image coordinates. Its behavior depends on camera quality, lighting and hand visibility. The source does not include benchmark measurements or automated tests.

---

> **The real achievement is not catching a circle — it is turning human movement into a language a computer can respond to.**
