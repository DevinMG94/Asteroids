import sys

import pygame
import constants

from player import Player
from logger import log_state, log_event
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    pygame.init()
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT), display = 0)
    clock = pygame.time.Clock()

    bg_image = pygame.image.load("BG.jpg")
    bg_image = pygame.transform.scale(bg_image, (constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
    font_score = pygame.font.Font(None, 54)
    font_score.set_bold(True)
    font_lives = pygame.font.Font(None, 36)
    font_lives.set_bold(True)

    asteroids = pygame.sprite.Group()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Shot.containers = (shots, updatable, drawable)
    AsteroidField.containers = updatable
    Asteroid.containers = (asteroids, updatable, drawable)
    Player.containers = (updatable, drawable)

    player = Player(constants.SCREEN_WIDTH / 2, constants.SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()

    dt = 0.0
    player_score: int = 0
    player_lives: int = 3
    kill_count: int = 0
    spawn_protection = 0

    while True:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        updatable.update(dt)

        spawn_protection = max(spawn_protection - dt, 0)

        for astro in asteroids:
            if astro.collides_with(player):
                if spawn_protection <= 0:
                    log_event("player_hit")
                    if player_lives > 1:
                        player_lives -= 1
                        player.position = pygame.Vector2(constants.SCREEN_WIDTH / 2, constants.SCREEN_HEIGHT / 2)
                        player.rotation = 0
                        spawn_protection = constants.INVULNERABILITY
                        break
                    else:
                        print("Game over!")
                        sys.exit()
                spawn_protection -= dt
                spawn_protection = max(spawn_protection, 0)

            for shot in shots:
                if astro.collides_with(shot):
                    log_event("asteroid_shot")
                    if astro.radius <= constants.ASTEROID_MIN_RADIUS:
                        player_score += constants.SCORE_SMALL
                    elif astro.radius < constants.ASTEROID_MAX_RADIUS:
                        player_score += constants.SCORE_MEDIUM
                    else:
                        player_score += constants.SCORE_LARGE
                    kill_count += 1
                    if kill_count % 100 == 0:
                        player_lives += 1
                    astro.split()
                    shot.kill()

        scoring = font_score.render(f"Score: {player_score:05d}", True, 'white')
        rect_score = scoring.get_rect(center=(constants.SCREEN_WIDTH/2, 35))

        lives = font_lives.render(f"Lives: {player_lives:02d}", True, 'green')
        rect_lives = lives.get_rect(center=(constants.SCREEN_WIDTH/2, 65))

        kills = font_lives.render(f"Kills: {kill_count:04d}", True, 'red')
        rect_kills = kills.get_rect(center=(constants.SCREEN_WIDTH/2, 95))

        screen.blit(bg_image, (0, 0))
        screen.blit(scoring, rect_score)
        screen.blit(lives, rect_lives)
        screen.blit(kills, rect_kills)

        for object in drawable:
            object.draw(screen)

        pygame.display.flip()
        dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()
