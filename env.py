import random

#================DESIGNING THE ROOM===================

SIZE = 10
WALLS = {(3, 2), (3, 3), (3, 4), (3, 5), (6, 5), (6, 6), (6, 7), (7, 5)}
MOVES = [(0, -1), (0, 1), (-1, 0), (1, 0)]  # up, down, left, right
MAX_STEPS = 100

#================HELPER FUNCTIONS===================

def step_from(pos, action):
    x, y = pos[0] + MOVES[action][0], pos[1] + MOVES[action][1]
    if 0 <= x < SIZE and 0 <= y < SIZE and (x, y) not in WALLS:   # Trial Moves
        return (x, y)
    return pos

def distance(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1]) # (distance): Counts Squares ignoring Walls

#================STARTING A ROUND===================
class Room:
    def __init__(self, seed=None):
        self.rng = random.Random(seed)
        self.free = [(x, y) for x in range(SIZE) for y in range(SIZE) # (seed): makes randomness repeatable
                     if (x, y) not in WALLS]
        self.reset()

    def reset(self):
        self.enemy, self.player = self.rng.sample(self.free, 2) # (self): Drops player and enemy on random squares
        self.steps = 0
        return self.state()

    def state(self):
        return (self.enemy, self.player)