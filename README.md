# Object-Oriented Breakout Arcade Game

A classic 2D Breakout arcade game built from scratch in Python using **Tkinter** and **Object-Oriented Programming (OOP)** principles.

![Gameplay Preview](assets/gameplay.png)

## Key Technical Features
* **Modular OOP Architecture:** Separates game entities and systems into dedicated classes (`Player`, `Ball`, `Blocks`, `CollisionManager`, `Score`, `Feedback`).
* **Custom Collision & Physics Engine:** Dedicated `CollisionManager` handles paddle, wall, and block intersections alongside session high-score tracking and instant keyboard restarts.
* **Zero External Dependencies:** Built purely with Python's standard `tkinter` library.

## How to Run Locally

1. **Clone the repository:**
   ```bash
   git https://github.com/nerurora-collab/breakout/
   cd breakout
   ```

2. **Run the game:**
   ```bash
   python game.py
   ```
   *(Note: On macOS/Linux, you may need to use `python3 game.py`.)*

## Controls
* **Left / Right Arrow Keys:** Move paddle
* **R:** Restart game after Game Over
