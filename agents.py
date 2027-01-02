"""
agents.py - Enemy brains for Learning Enemy AI.

Contains a random bot, a chaser bot, a breadth-first search
pathfinder and a Q-learning agent that learns from rewards.

Author: Hrishi Mazumdar (radi8og)
"""

import random
from collections import deque

from env import step_from, distance  # helpers from env.py

#================SIMPLE BOTS===================

def random_bot(state):
    return random.randrange(4) 

def chaser_bot(state):
    enemy, player = state
    return min(range(4), key=lambda a: distance(step_from(enemy, a), player))

#================PATHFINDER BOT===================

def bfs_bot(state):
    enemy, player = state
    queue = deque((step_from(enemy, a), a) for a in range(4))
    seen = {enemy}
    while queue:
        pos, first = queue.popleft()
        if pos == player:
            return first
        if pos in seen:
            continue
        seen.add(pos)
        for a in range(4):
            queue.append((step_from(pos, a), first))
    return random.randrange(4)

#================LEARNER BOT'S MEMORY AND CHOICE===================

class QAgent:
    def __init__(self, table=None):
        self.q = table if table is not None else {}

    def values(self, state):
        return self.q.setdefault(state, [0.0] * 4)

    def act(self, state, epsilon=0.0):
        if random.random() < epsilon:
            return random.randrange(4)
        v = self.values(state)
        best = max(v)
        return random.choice([a for a in range(4) if v[a] == best])

#================LEARNING SYSTEM===================

    def learn(self, s, a, reward, s2, caught, alpha=0.1, gamma=0.95):
        future = 0.0 if caught else gamma * max(self.values(s2))
        v = self.values(s)
        v[a] += alpha * (reward + future - v[a])

        

