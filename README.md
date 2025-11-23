# Kids Game

A simple 2D dungeon‑crawler built with **Python** and **Pygame**.

## Prerequisites
- Python 3.10 or newer
- `venv` (standard library)
- Internet connection to install dependencies

## Setup
```bash
# Clone the repository (if you haven't already)
git clone <repo‑url>
cd kids-game

# Create a virtual environment
python3 -m venv venv

# Activate the environment
source venv/bin/activate   # macOS / Linux
# .\venv\Scripts\activate   # Windows

# Install required packages
pip install -r requirements.txt
```

## Run the game
```bash
python main.py
```

The game window will open. Use the arrow keys (or WASD) to move, and the space bar to attack.

## Controls
- **Move**: Arrow keys or **W/A/S/D**
- **Attack**: **Space**
- **Restart after Game Over**: Press any key

## Development
- To add new levels, edit the files in `src/maps/` (e.g., `level1.py`, `level2.py`, `level3.py`).
- Entity logic lives in `src/entities/`.
- UI/HUD is defined in `src/ui.py`.

