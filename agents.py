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
