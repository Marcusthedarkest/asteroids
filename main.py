import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state  
pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
def main():
    print("Starting Asteroids with pygame version:", pygame.version.ver)
    print("Screen width:", SCREEN_WIDTH) 
    print("Screen height:", SCREEN_HEIGHT)

if __name__ == "__main__":
    main()
while True:
    log_state()
    screen.fill("black")
    pygame.display.flip()
    