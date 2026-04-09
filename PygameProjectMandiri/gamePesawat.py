import pygame
import random
import os

pygame.init()

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Game Pesawat")

clock = pygame.time.Clock()

def load_image(name):
    fullname = os.path.join('', name)
    try:
        image = pygame.image.load(fullname)
    except pygame.error as message:
        print(f"Gagal memuat gambar: {name}")
        image = pygame.Surface((30,30))
        image.fill(255, 0, 255)
        return image

    if name.endswith('.png'):
        return image.convert_alpha()
    else:
        return image.convert()

class GameEntity(pygame.sprite.Sprite):
    def __init__(self, image_name, x, y):
        super().__init__()

        self.image = load_image(image_name)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

class Player(GameEntity):
    def __init__(self):
        super().__init__("PesawatJetPemain-removebg-preview.png", SCREEN_WIDTH // 2 - 25, SCREEN_HEIGHT - 70)
        self.image = pygame.transform.scale(self.image, (60, 60))
        self.rect = self.image.get_rect(center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT - 50))
        self.mask = pygame.mask.from_surface(self.image)
        self.speed = 8

    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and self.rect.x > 0:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] and self.rect.x < SCREEN_WIDTH - self.rect.width:
            self.rect.x += self.speed

    def shoot(self):
        bullet = Bullet(self.rect.centerx, self.rect.top)
        return bullet

class Bullet(GameEntity):
    def __init__(self, x, y):
        super().__init__("Peluru-removebg-preview.png", x - 5, y)
        self.image = pygame.transform.scale(self.image, (50, 50))
        self.rect = self.image.get_rect(centerx = x, centery = y)
        self.image = pygame.transform.rotate(self.image, 90)
        self.mask = pygame.mask.from_surface(self.image)
        self.speed = -10

    def update(self):
        self.rect.y += self.speed
        if self.rect.y < 0:
            self.kill()

class Enemy(GameEntity):
    def __init__(self):
        x = random.randrange(0, SCREEN_WIDTH - 40)
        y = random.randrange(-150, -50)

        super().__init__("PesawatJetMusuh-removebg-preview.png", x, y)
        self.image = pygame.transform.scale(self.image, (50, 50))
        self.image = pygame.transform.flip(self.image, False, True)
        self.mask = pygame.mask.from_surface(self.image)
        self.speed = random.randrange(2, 4)

    def update(self):
        self.rect.y += self.speed
        if self.rect.y > SCREEN_HEIGHT:
            self.rect.y = random.randrange(-100, -40)
            self.rect.x = random.randrange(0, SCREEN_WIDTH - 40)

all_sprites = pygame.sprite.Group()
enemies = pygame.sprite.Group()
bullets = pygame.sprite.Group()

player_obj = Player()
all_sprites.add(player_obj)

for i in range(8):
    enemy_object = Enemy()
    all_sprites.add(enemy_object)
    enemies.add(enemy_object)

game_over = False
score = 0
font = pygame.font.SysFont("Arial", 30)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not game_over:
                new_bullet = player_obj.shoot()
                all_sprites.add(new_bullet)
                bullets.add(new_bullet)
    if not game_over:
        all_sprites.update()

        hits = pygame.sprite.groupcollide(enemies, bullets, True, True, pygame.sprite.collide_mask)
        for hit in hits:
            score += 10
            new_enemy = Enemy()
            all_sprites.add(new_enemy)
            enemies.add(new_enemy)

        if pygame.sprite.spritecollide(player_obj, enemies, False, pygame.sprite.collide_mask):
            game_over = True

    screen.fill(BLACK)
    all_sprites.draw(screen)

    score_text = font.render(f"Score : {score}", True, WHITE)
    screen.blit(score_text, (10, 10))

    if game_over:
        go_text = font.render("GAME OVER", True, WHITE)
        text_rect = go_text.get_rect(center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        screen.blit(go_text, text_rect)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()

