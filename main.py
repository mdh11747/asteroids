import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from asteroidfield import AsteroidField
from asteroid import Asteroid
import sys
from shot import Shot

def main():
	print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
	pygame.init()
    
	print(f"Screen width: {SCREEN_WIDTH}")
	print(f"Screen height: {SCREEN_HEIGHT}")
	screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
	
	clock = pygame.time.Clock()
	dt = 0

	updatable = pygame.sprite.Group()
	drawable = pygame.sprite.Group()
	Player.containers = (updatable, drawable)	
	
	asteroids = pygame.sprite.Group()
	Asteroid.containers = (asteroids, updatable, drawable)	

	AsteroidField.containers = (updatable)

	field = AsteroidField()	

	shots = pygame.sprite.Group()
	Shot.containers = (shots, drawable, updatable)

	x = SCREEN_WIDTH / 2
	y = SCREEN_HEIGHT / 2
	player = Player(x, y)
	
	while True:
		log_state()
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				return
		screen.fill("black")
		for draw_item in drawable:
			draw_item.draw(screen)
		pygame.display.flip()
		tick_time = clock.tick(60)
		dt = tick_time / 1000
		updatable.update(dt)
		player.shot_cooldown -= dt		
		for asteroid in asteroids:
			if asteroid.collides_with(player):
				log_event("player_hit")
				print("Game over!")
				sys.exit()
			for shot in shots:
				if asteroid.collides_with(shot):
					log_event("asteroid_shot")
					asteroid.split()
					shot.kill()

if __name__ == "__main__":
    main()
