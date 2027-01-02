import random
from collections import deque

from env import step_from, distance  # helpers from env.py

#================SIMPLE BOTS===================

def random_bot(state):
    return random.randrange(4) 

def chaser_bot(state):
    enemy, player = state
    return min(range(4), key=lambda a: distance(step_from(enemy, a), player))

