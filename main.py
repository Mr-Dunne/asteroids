import pygame
from constants import *
from player import Player
from asteroidfield import AsteroidField
from asteroid import Asteroid
from shot import Shot




def main():
    pygame.init()
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    score = 0
    font = pygame.font.SysFont(None, 48)  # 'None' gets the default system font

    
    clock = pygame.time.Clock()
    dt = 0

    # Groups come first, before objects are istantiated
    shots = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    # Set the class variable 'containers' to the groups we want each class to be added
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Player.containers = (updatable, drawable)
    Shot.containers = (shots, updatable, drawable)

        # Now we can create instances of our objects
    asteroid_field = AsteroidField()
    player = Player(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)

    while True:
        for event in pygame.event.get():
         if event.type == pygame.QUIT:
            return
         
        dt = clock.tick(60) / 1000
        score_text = font.render(f'Score: {score}', True, (255, 255, 255))
        

        # update positions
        for obj in updatable:
            obj.update(dt)
        if player.shot_timer > 0:
            player.shot_timer -= dt

        # check for collisions
        for asteroid in asteroids:
            if player.check_collision(asteroid):
                print("Game over!")
                return
            for shot in shots:
                if shot.check_collision(asteroid):
                    asteroid.split()
                    shot.kill()
                    score += 1
                    break

        # draw everything
        screen.fill("black")

        screen.blit(score_text, (10, 10))
        
        
        for obj in drawable:
            obj.draw(screen)
        
        
        pygame.display.flip()
          # Limit to 60 FPS

if __name__ == "__main__":
    main()
