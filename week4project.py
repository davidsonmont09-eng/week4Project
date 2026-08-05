#golden apples are a work in progress
#this is an edit to my file
import pygame
from pygame.locals import *
import random
import sys
 
pygame.init()
pygame.mixer.init()
vec = pygame.math.Vector2
 
HEIGHT = 600
WIDTH = 850
GROUND_Y = HEIGHT - 60
ACC = 1
FRIC = -0.12
SCORE_FONT = pygame.font.Font("Pixelta.ttf", 50)
SCORE = 0
LIVES_FONT = pygame.font.Font("Pixelta.ttf", 50)
LIVES = 3
catch_sound = pygame.mixer.Sound("ding.mp3")
missed_sound = pygame.mixer.Sound("miss.mp3")

FramePerSec = pygame.time.Clock()


class DisplaySurface:
    def __init__(self, size):
        self.surface = pygame.display.set_mode(size)
        pygame.display.set_caption("Game")

    def clear(self, color):
        self.surface.fill(color)

    def draw(self, sprite):
        if hasattr(sprite, "surf") and hasattr(sprite, "rect"):
            self.surface.blit(sprite.surf, sprite.rect)

    def draw_text(self, text, position, color=(0, 0, 0)):
        rendered = SCORE_FONT.render(text, True, color)
        self.surface.blit(rendered, position)

    #def draw_text(self, text, position, color=(0, 0, 0)):
    #        rendered = LIVES_FONT.render(text, True, color)
    #        self.surface.blit(rendered, position)

    def update(self):
        pygame.display.update()


displaysurface = DisplaySurface((WIDTH, HEIGHT))

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__() 
        self.surf = pygame.image.load("basket.png").convert_alpha()
        self.surf = pygame.transform.scale(self.surf, (80, 70))
        self.rect = self.surf.get_rect(center = (10, 410))
        self.pos = vec((10, 580))
        self.vel = vec(0,0)
        self.acc = vec(0,0)

    def move(self):
        self.acc = vec(0,0)
 
        pressed_keys = pygame.key.get_pressed()
            
        if pressed_keys[K_LEFT]:
            self.acc.x = -ACC
        if pressed_keys[K_RIGHT]:
            self.acc.x = ACC  

        self.acc.x += self.vel.x * FRIC
        self.vel += self.acc
        self.pos += self.vel + 0.5 * self.acc

        if self.pos.x < self.rect.width / 2:
            self.pos.x = self.rect.width / 2

        if self.pos.x > WIDTH - self.rect.width / 2:
            self.pos.x = WIDTH - self.rect.width / 2
     
        self.rect.midbottom = self.pos

    def update(self):
        self.move()

class Apple(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        self.surf = pygame.Surface((10, 18))
        self.surf = pygame.image.load("apple.png").convert_alpha()
        self.surf = pygame.transform.scale(self.surf, (40, 50))
        self.rect = self.surf.get_rect()
        self.rect.x = random.randint(0, WIDTH - self.rect.width)
        self.rect.y = -self.rect.height
        self.speed = random.randint(5, 8)

    def move(self):
        self.rect.y += self.speed
        if self.rect.top > HEIGHT:
            self.kill()

class goldenApple(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        
        self.surf = pygame.Surface((10, 18))
        self.surf = pygame.image.load("goldenApple.png").convert_alpha()
        self.surf = pygame.transform.scale(self.surf, (55, 50))
        self.rect = self.surf.get_rect()
        self.rect.x = random.randint(0, WIDTH - self.rect.width)
        self.rect.y = -self.rect.height
        self.speed = random.randint(5, 8)

    def move(self):
        self.rect.y += self.speed
 
class platform(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        #self.surf = pygame.Surface((WIDTH, 20))
        #self.surf.fill((63, 155, 11))
        self.surf = pygame.image.load("grass.png").convert_alpha()
        self.surf = pygame.transform.scale(self.surf, (1104, 336))
        self.rect = self.surf.get_rect(center = (420,710))


 
PT1 = platform()
P1 = Player()


apples = pygame.sprite.Group()
goldenApples = pygame.sprite.Group()
ground = pygame.sprite.Group()


all_sprites = pygame.sprite.Group()
all_sprites.add(PT1)
all_sprites.add(P1)

running = True

clock = pygame.time.Clock()

SPAWN_OBSTACLE = pygame.USEREVENT + 1

pygame.time.set_timer(SPAWN_OBSTACLE, random.randint(1200, 2200))
#(1200, 2200)
while running:
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()


        if event.type == SPAWN_OBSTACLE:

            if random.randint(1, 10) == 1: 
                new_apple = goldenApple()
                goldenApples.add(new_apple)
            else:
                new_apple = Apple()
                apples.add(new_apple)

            all_sprites.add(new_apple)

            pygame.time.set_timer(SPAWN_OBSTACLE, random.randint(1000,1400))
     
    displaysurface.clear((135, 206, 235))
 
    for entity in all_sprites:
        displaysurface.draw(entity)

    caught_apples = pygame.sprite.spritecollide(P1, apples, True)

    for apple in caught_apples:
        SCORE += 1

    caught_golden = pygame.sprite.spritecollide(P1, goldenApples, True)

    for apple in caught_golden:
        SCORE += 5

    if caught_apples or caught_golden:
        catch_sound.play()

    missed_apples = pygame.sprite.spritecollide(PT1, apples, True)
    missed_golden = pygame.sprite.spritecollide(PT1, goldenApples, True)

    if missed_apples or missed_golden:
        LIVES -= len(missed_apples) + len(missed_golden)
        missed_sound.play()


    if LIVES == 0:
         
         displaysurface.draw_text("GAME OVER", (320,250), (0,0,0))
         displaysurface.update()
         pygame.time.wait(1000)
         running = False


         
    displaysurface.draw_text(f"Apples: {SCORE}", (10, 10))

    displaysurface.draw_text(f"Lives: {LIVES}", (10, 70))

    displaysurface.update()
    P1.move()
    for apple in apples:
            apple.move()

    for golden in goldenApples:
        golden.move()

    #if pygame.sprite.spritecollide(P1, apples, False):
    #        running = True  # e.g. end game on hit
