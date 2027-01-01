import random

#================DESIGNING THE ROOM===================

SIZE = 10
WALLS = {(3, 2), (3, 3), (3, 4), (3, 5), (6, 5), (6, 6), (6, 7), (7, 5)}
MOVES = [(0, -1), (0, 1), (-1, 0), (1, 0)]  # up, down, left, right
MAX_STEPS = 100

