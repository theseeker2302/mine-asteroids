import pygame
import sys
from logger import log_state, log_event
from player import *
from constants import *
from asteroid import *
from asteroidfield import AsteroidField

def main():
    pygame.init()

    clock = pygame.time.Clock()
    dt = 0
    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
   
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    Shots.containers = (shots,updatable, drawable)
    AsteroidField.containers = (updatable)
    
    player = Player(x,y)
    field = AsteroidField()

    # Main Game Loop
    while True:

        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
    
        updatable.update(dt)
        
        for aster in asteroids:
            if player.collides_with(aster):
                log_event("player_hit")
                print("Game Over!")
                sys.exit()
            for shot in shots:
                if aster.collides_with(shot):
                    log_event("asteroid_shot")
                    aster.split()
                    shot.kill()
            else:
                continue

        for bar in drawable:
            bar.draw(screen)
        
        pygame.display.flip()
        dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()
