# Game Configuration
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60
FRAME_DELAY = 1000 // FPS  # milliseconds per frame
BPM = 120  # Beats per minute for difficulty scaling

# Colors
BLACK = "#000000"
WHITE = "#FFFFFF"
RED = "#FF0000"
GREEN = "#00FF00"
BLUE = "#0000FF"
YELLOW = "#FFFF00"
CYAN = "#00FFFF"
MAGENTA = "#FF00FF"
GRAY = "#808080"
DARK_GRAY = "#333333"

# Note lanes (x coordinates)
LANES = {
    'left': 100,
    'down': 250,
    'up': 400,
    'right': 550,
}

LANE_COLORS = {
    'left': CYAN,
    'down': MAGENTA,
    'up': GREEN,
    'right': YELLOW,
}

# Hit window (pixels, scaled by NOTE_SPEED)
HIT_WINDOW = 100
PERFECT_WINDOW = 20  # Much stricter
GREAT_WINDOW = 45   # Much stricter
GOOD_WINDOW = 75    # Much stricter

# Scoring
PERFECT_SCORE = 100
GREAT_SCORE = 75
GOOD_SCORE = 50

# Note properties
NOTE_SIZE = 40
NOTE_SPEED = 8  # Faster notes (was 5)
SPAWN_Y = 0
HIT_LINE_Y = 400
