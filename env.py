import random

"""
env.py - Game rules for Learning Enemy AI.

Defines the 10x10 room, the walls, player and enemy movement,
and the rewards used for Q-learning.

Author: Hrishi Mazumdar (radi8og)
"""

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

    #================COMPUTER PLAYER===================
    def move_player(self):
        roll = self.rng.random()
        if roll < 0.3:          # hesitates, so it can be caught
            return
        options = [step_from(self.player, a) for a in range(4)]
        if roll < 0.5:          # random move
            self.player = self.rng.choice(options)
        else:                   # run away
            best = max(distance(p, self.enemy) for p in options)
            self.player = self.rng.choice(
                [p for p in options if distance(p, self.enemy) == best])

    #================ENEMY FIRST TURN===================
    def step(self, action):
        self.steps += 1
        self.enemy = step_from(self.enemy, action)
        caught = self.enemy == self.player
        if not caught:
            self.move_player()
            caught = self.enemy == self.player
        reward = 10.0 if caught else -0.1
        timeout = self.steps >= MAX_STEPS
        return self.state(), reward, caught, timeout