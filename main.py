import sys
import pygame
from asteroid import Asteroid
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_event, log_state
from player import Player
from asteroidfield import AsteroidField
from shot import Shot

def main():
    print("Starting Asteroids with pygame version:", pygame.version.ver)
    print("Screen width:", SCREEN_WIDTH)
    print("Screen height:", SCREEN_HEIGHT)
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    Shot.containers = (shots, updatable, drawable)
    AsteroidField.containers = updatable
    pygame.init()
    asteroid_field = AsteroidField()
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    
    while True:
        dt = clock.tick(60) / 1000  
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        updatable.update(dt)
        for sprite in drawable:
            sprite.draw(screen) 
        pygame.display.flip()
        for asteroid in asteroids:
            if (
                asteroid.position - player.position
            ).length() < asteroid.radius + player.radius:
                log_event("player_hit")
                print("Game Over")
                sys.exit()
        for asteroid in asteroids:
            for shot in shots:
                if (
                    asteroid.position - shot.position
                ).length() < asteroid.radius + shot.radius:
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()
if __name__ == "__main__":
    main()
