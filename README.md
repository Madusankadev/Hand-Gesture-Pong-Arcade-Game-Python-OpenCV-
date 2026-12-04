# Hand Gesture Ping Pong Game (Python, OpenCV, MediaPipe)

A two-player ping pong game controlled with **hand gestures** through a webcam. No keyboard or mouse is needed to play: each player moves their index finger up and down in front of the camera to move their racket.

Built with **Python**, **OpenCV** (video and drawing) and **MediaPipe Hands** (real-time hand tracking).

---


## Features

- Real-time hand tracking for up to **2 hands** at the same time
- **Index fingertip** (MediaPipe landmark 8) controls the racket's vertical position
- Left and right hands are detected separately, so each hand controls its own racket (blue racket on the left, red racket on the right)
- Ball moves with constant speed and bounces off the top and bottom edges
- Ball bounces back when it hits a racket, and the player scores a point
- Game ends when a player misses the ball
- Separate **score dashboard** window showing both players' points
- Winner or draw message shown on screen when the game ends
- Keyboard controls: `r` to restart, `q` to quit
- Webcam feed is the game background (1280 x 720, 30 FPS, MJPG)

---

## How it works

```
Webcam frame ──► convert BGR to RGB ──► MediaPipe Hands
                                              │
                      21 landmarks per hand + Left/Right label
                                              ▼
                 Index fingertip Y position ──► racket Y position
                                              │
              Ball movement, wall bounce, racket collision, scoring
                                              ▼
                 Draw rackets + ball on frame ──► OpenCV windows
                                      ("game" and "dashboard")
```

1. Each frame is read from the webcam with OpenCV.
2. The frame is passed to MediaPipe, which returns hand landmarks and whether each hand is Left or Right.
3. The Y coordinate of the index fingertip is used as the racket centre (only inside a valid range, so the racket stays on screen).
4. The ball position is updated every frame. When the ball reaches a side, the game checks whether the racket covers the ball's Y position. If yes, the ball reverses direction and the player scores. If not, the game is over.
5. Rackets, ball, scores and messages are drawn with OpenCV.

---

## Tech stack

| Area | Technology |
|---|---|
| Language | Python 3 |
| Computer vision | OpenCV (`opencv-python`) |
| Hand tracking | MediaPipe Hands |
| Numerical arrays | NumPy |

---

## Project structure

```
HandGesturePingPong/
├── pingpong_multiplayer.py     # Two-player version (this code)
├── pingpong_singleplayer.py    # Single-player version (add here)
├── requirements.txt
├── docs/
│   └── screenshots/
└── README.md
```

---

## Getting started

### Prerequisites
- Python 3.9 to 3.11
- A webcam
- Windows (the code uses `cv2.CAP_DSHOW`; see Platform notes)

### Install

```bash
git clone https://github.com/<your-username>/<repo-name>.git
cd <repo-name>
pip install -r requirements.txt
```

`requirements.txt`:

```
opencv-python
mediapipe
numpy
```

### Run

```bash
python pingpong_multiplayer.py
```

### Controls

| Action | How |
|---|---|
| Move left racket | Move your **right hand** index finger up or down |
| Move right racket | Move your **left hand** index finger up or down |
| Restart | Press `r` |
| Quit | Press `q` |

Stand so that both hands are visible to the camera. The hand labels come from the unmirrored camera image, so your right hand controls the left racket.

---

## Platform notes

- `cv2.CAP_DSHOW` is Windows only. On Linux or macOS, change `cv2.VideoCapture(0, cv2.CAP_DSHOW)` to `cv2.VideoCapture(0)`.
- The score dashboard window is moved to `x = 1920`, which places it on a second monitor. If you only have one screen, change `cv2.moveWindow('dashboard', 1920, 0)` to `cv2.moveWindow('dashboard', 0, 0)`.

---

## Game rules

1. Each player controls one racket with the index finger.
2. Every successful return scores 1 point for that player.
3. When a player misses the ball, the game ends.
4. The player with more points wins. Equal points is a draw.

---

## Known limitations and future work

- The ball speed stays constant (add speed increase and a difficulty setting)
- The ball keeps moving after "Game Over" until restart (stop or reset the ball when the game ends)
- The ball always starts moving in the same direction (add random start direction)
- Hand tracking can lose a hand in poor lighting or with a cluttered background
- Fix text typos in the on-screen messages ("Player", "quit")
- Add sound effects, a countdown before the game starts, and a menu for single or multiplayer
- Add automated tests for the scoring and collision logic by moving them into separate functions

---

## Testing ideas

| Test | Expected result |
|---|---|
| No hand in view | Rackets stay at their last position, game does not crash |
| Two hands, one per side | Each hand moves only its own racket |
| Finger near top or bottom edge | Racket stays inside the screen |
| Ball hits the racket | Ball reverses and score increases by 1 |
| Ball misses the racket | "Game Over" is shown and the winner message appears |
| Press `r` after game over | Score resets and the ball returns to the centre |
| Press `q` | Windows close and the camera is released |

---

## Author

**Ishara Madhushankha**: Software Engineering student (BCU)
GitHub: [add link] | Email: isharamadhushankha.dev@gmail.com

## License

Add a license (for example MIT) or state that the project is for learning purposes.
