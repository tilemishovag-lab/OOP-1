import pygame
import sys
import random
import datetime
import os


class Player(pygame.sprite.Sprite):
    def __init__(self, x, y, all_sprites, bullets, shoot_sound, base_dir):
        super().__init__()
        try:
            img = pygame.image.load(os.path.join(base_dir, "player3.png")).convert_alpha()
            self.image = pygame.transform.scale(img, (60, 60))
        except Exception:
            self.image = pygame.Surface((50, 50))
            self.image.fill((97, 175, 239))

        self.rect = self.image.get_rect(center=(x, y))
        self.speed = 6
        self.all_sprites = all_sprites
        self.bullets = bullets
        self.shoot_sound = shoot_sound
        self.last_shot = 0

    def update(self, w, h):
        keys = pygame.key.get_pressed()
        if (keys[pygame.K_LEFT] or keys[pygame.K_a]) and self.rect.left > 0:
            self.rect.x -= self.speed
        if (keys[pygame.K_RIGHT] or keys[pygame.K_d]) and self.rect.right < w:
            self.rect.x += self.speed
        if (keys[pygame.K_UP] or keys[pygame.K_w]) and self.rect.top > 0:
            self.rect.y -= self.speed
        if (keys[pygame.K_DOWN] or keys[pygame.K_s]) and self.rect.bottom < h:
            self.rect.y += self.speed
        if keys[pygame.K_SPACE]:
            self.shoot()

    def shoot(self):
        now = pygame.time.get_ticks()
        if now - self.last_shot > 250:
            self.last_shot = now
            bullet = Bullet(self.rect.centerx, self.rect.top)
            self.all_sprites.add(bullet)
            self.bullets.add(bullet)
            if self.shoot_sound:
                self.shoot_sound.play()


class Item(pygame.sprite.Sprite):
    def __init__(self, w, color, speed):
        super().__init__()
        self.image = pygame.Surface((32, 32))
        self.image.fill(color)
        self.rect = self.image.get_rect(x=random.randint(0, w - 32), y=random.randint(-120, -30))
        self.speed = speed

    def update(self, w, h):
        self.rect.y += self.speed
        if self.rect.top > h:
            self.rect.x = random.randint(0, w - 32)
            self.rect.y = random.randint(-120, -30)


class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((6, 15))
        self.image.fill((255, 220, 50))
        self.rect = self.image.get_rect(centerx=x, bottom=y)

    def update(self, w, h):
        self.rect.y -= 10
        if self.rect.bottom < 0:
            self.kill()


class Game:
    def __init__(self):
        pygame.mixer.pre_init(44100, -16, 2, 512)
        pygame.init()
        self.w, self.h = 800, 600
        self.screen = pygame.display.set_mode((self.w, self.h))
        pygame.display.set_caption("My little baby TG 3")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("arial", 32, bold=True)

        self.score = 0
        self.lives = 5
        self.game_over = False

        base_dir = os.path.dirname(os.path.abspath(__file__))
        try:
            self.shoot_sound = pygame.mixer.Sound(os.path.join(base_dir, "sound3.mp3"))
            self.shoot_sound.set_volume(0.5)
        except Exception:
            self.shoot_sound = None

        try:
            pygame.mixer.music.load(os.path.join(base_dir, "music3..mp3"))
            pygame.mixer.music.set_volume(0.3)
            pygame.mixer.music.play(-1)
        except Exception:
            pass

        self.all_sprites = pygame.sprite.Group()
        self.enemies = pygame.sprite.Group()
        self.bonuses = pygame.sprite.Group()
        self.bullets = pygame.sprite.Group()

        self.player = Player(self.w // 2, self.h - 70, self.all_sprites, self.bullets, self.shoot_sound, base_dir)
        self.all_sprites.add(self.player)

        for _ in range(4):
            e = Item(self.w, (255, 140, 0), random.randint(2, 4))
            self.all_sprites.add(e)
            self.enemies.add(e)

        for _ in range(2):
            b = Item(self.w, (100, 200, 255), 3)
            self.all_sprites.add(b)
            self.bonuses.add(b)

    def _save_results(self):
        now = datetime.datetime.now()
        with open("result.txt", "a", encoding="utf-8") as file:
            file.write(f"{now} | Очки: {self.score}\n")

    def run(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                    pygame.quit()
                    sys.exit()

            if not self.game_over:
                self.all_sprites.update(self.w, self.h)

                for _ in pygame.sprite.groupcollide(self.enemies, self.bullets, True, True):
                    self.score += 10
                    e = Item(self.w, (255, 140, 0), random.randint(3, 6))
                    self.all_sprites.add(e)
                    self.enemies.add(e)

                for _ in pygame.sprite.spritecollide(self.player, self.bonuses, True):
                    self.score += 15
                    b = Item(self.w, (100, 200, 255), 3)
                    self.all_sprites.add(b)
                    self.bonuses.add(b)

                for _ in pygame.sprite.spritecollide(self.player, self.enemies, True):
                    self.lives -= 1
                    e = Item(self.w, (255, 140, 0), random.randint(3, 6))
                    self.all_sprites.add(e)
                    self.enemies.add(e)
                    if self.lives <= 0:
                        self.game_over = True
                        pygame.mixer.music.stop()
                        self._save_results()

            self.screen.fill((35, 20, 55))
            self.all_sprites.draw(self.screen)
            self.screen.blit(self.font.render(f"Очки: {self.score}  Жизни: {self.lives}", True, (255, 255, 255)), (15, 15))

            if self.game_over:
                self.screen.blit(self.font.render("GAME OVER!", True, (255, 60, 60)), (300, 280))

            pygame.display.flip()
            self.clock.tick(60)


if __name__ == "__main__":
    Game().run()