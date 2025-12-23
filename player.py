from constants import PLAYER_RADIUS
from cicleshape import CircleShape

class Player(CircleShape):
    def __init__(self, x, y, PLAYER_RADIUS):
        super().__init__(x, y, PLAYER_RADIUS)