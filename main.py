import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state  
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
def main():
    
    pygame.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    
    print("Starting Asteroids with pygame version:", pygame.version.ver)
    print("Screen width:", SCREEN_WIDTH) 
    print("Screen height:", SCREEN_HEIGHT)


    clock = pygame.time.Clock()
    dt = 0

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        pygame.display.flip()

        dt = clock.tick(60) / 1000.0
        print(dt)   # Print the time step for debugging purposes
if __name__ == "__main__":
    main()

        
