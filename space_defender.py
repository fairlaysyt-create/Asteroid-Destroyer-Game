## making very simple space game in python.

import time
import pygame
import random
pygame.font.init()
pygame.init()

WIDTH, HEIGHT = 1000, 800
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Defender")
## adding the background to the game.
BG = pygame.transform.scale(pygame.image.load("space.png"), (WIDTH, HEIGHT))
##initilizing all the constant variables for player
PLAYER_HEIGHT = 60
PLAYER_WIDTH = 60
PLAYER_VEL = 5
## initilizing the constant variables for the stars
STAR_WIDTH = 40
STAR_HEIGHT = 40
STAR_VEL = 5
##adding constants for the lasers to the game
LASER_WIDTH = 15
LASER_HEIGHT = 50
LASER_VEL = 12
##adding a image overlay on top of the rectangle so we have a spaceship as our player
PLAYER_IMG = pygame.image.load("spaceship.jpg").convert()
PLAYER_IMG = pygame.transform.scale(PLAYER_IMG,(PLAYER_WIDTH,PLAYER_HEIGHT))
## removes the black particles from the BG to make the image transparent
PLAYER_IMG.set_colorkey((0,0,0))

##adding a image overlay on top of the rectangle so we have a asteroid as our projectiles
STAR_IMG = pygame.image.load("asteroid.jpg").convert()
STAR_IMG = pygame.transform.scale(STAR_IMG ,(STAR_WIDTH, STAR_HEIGHT))
## removes the black particles from the BG to make the image transparent
STAR_IMG.set_colorkey((0,0,0))

LASER_IMG = pygame.image.load("laser.png").convert()
LASER_IMG = pygame.transform.scale(LASER_IMG,(LASER_WIDTH, LASER_HEIGHT))
LASER_IMG.set_colorkey((0,0,0))


FONT = pygame.font.SysFont("comicsans", 30)

def draw(player, elapsed_time, stars, lasers, asteroids_destroyed):
	WIN.blit(BG,(0, 0))

	time_text = FONT.render(f"Time: {round(elapsed_time)}s", 1, "white")
	WIN.blit(time_text, (10,10))
	asteroids_destroyed_text = FONT.render(f"Asteroids Destroyed: {asteroids_destroyed}", 1, "white")
	WIN.blit(asteroids_destroyed_text,(WIDTH - asteroids_destroyed_text.get_width() - 10, 10))
	
	#pygame.draw.rect(WIN, "red", player)
	## rendering our player model as a spaceship
	WIN.blit(PLAYER_IMG, player)

	for star in stars:
		#pygame.draw.rect(WIN, "white", star)
		## rendering the images of the asteroids
		WIN.blit(STAR_IMG, star)

	
	for laser in lasers:
		WIN.blit(LASER_IMG, laser)

	pygame.display.update()



def shoot_laser(player, lasers):
	laser = pygame.Rect(0,0, LASER_WIDTH, LASER_HEIGHT)
	laser.midbottom = player.midtop
	lasers.append(laser)


def move_lasers(lasers):
	for laser in lasers[:]:
		laser.y -= LASER_VEL
		if laser.bottom <= 0:
			lasers.remove(laser)

def laser_collision(lasers, stars, asteroids_destroyed):
	for laser in lasers[:]:
		for star in stars[:]:
			if laser.colliderect(star):
				lasers.remove(laser)
				stars.remove(star)
				asteroids_destroyed += 1
				break
	return asteroids_destroyed


def main():
	run = True

	player = pygame.Rect(200, HEIGHT - PLAYER_HEIGHT, PLAYER_WIDTH, PLAYER_HEIGHT)

	clock = pygame.time.Clock()

	start_time = time.time()
	elapsed_time = 0

	star_add_increment = 2000
	star_count = 0
	asteroids_destroyed = 0

	stars = []
	lasers = []
	hit = False

## handling the spawns of the asteroids
	while run:
		star_count += clock.tick(60)
		elapsed_time = time.time() - start_time

		if star_count > star_add_increment:
			for _ in range(3):
				star_x = random.randint(0, WIDTH - STAR_WIDTH)
				star = pygame.Rect(star_x, -STAR_HEIGHT, STAR_WIDTH, STAR_HEIGHT)
				stars.append(star)


			star_add_increment = max(200, star_add_increment - 50)
			star_count = 0

## handling all movement in the game
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				run = False
				break
			

			if hit and event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
				stars, start_time, elapsed_time, star_add_increment, star_count, hit, asteroids_destroyed =reset_game()
				

			if not hit and event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
				shoot_laser(player, lasers)
		

		keys = pygame.key.get_pressed()
		if keys[pygame.K_LEFT] and player.x - PLAYER_VEL >= 0:
			player.x -= PLAYER_VEL
		if keys[pygame.K_RIGHT] and player.x + PLAYER_VEL + player.width <= WIDTH:
			player.x += PLAYER_VEL
		
		for star in stars[:]:
			star.y += STAR_VEL
			if star.y > HEIGHT:
				stars.remove(star)
			elif star.y + star.height >= player.y and star.colliderect(player):
				stars.remove(star)
				hit = True
				break

		if not hit:
			move_lasers(lasers)
			asteroids_destroyed = laser_collision(lasers, stars, asteroids_destroyed)
			draw(player, elapsed_time, stars, lasers, asteroids_destroyed)	
		

		if hit:
			lost_text = FONT.render("You Hit a Asteroid Game Over! Press Enter to restart.",1,"white")
			WIN.blit(lost_text,(WIDTH / 2 -lost_text.get_width() / 2, HEIGHT / 2 - lost_text.get_height() / 2))
			pygame.display.update()
			#pygame.time.delay(3000)
			#break
		



## game over state
def reset_game():
	stars = []
	start_time = time.time()
	elapsed_time = 0
	star_add_increment = 2000
	star_count = 0
	hit = False
	asteroids_destroyed = 0

	return stars, start_time, elapsed_time, star_add_increment, star_count, hit, asteroids_destroyed

	







		







if __name__ == "__main__":
	main()