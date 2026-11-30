import datetime
import math
import os
import random
import sys
import pygame


class Player(pygame.sprite.Sprite):
    def __init__(self, x, y, all_sprites, bullets, shoot_sound):
        super().__init__()
        self.image = self._make_basket()
        self.rect = self.image.get_rect(center=(x, y))
        self.speed = 6
        self.all_sprites = all_sprites
        self.bullets = bullets
        self.shoot_sound = shoot_sound
        self.last_shot = 0

    @staticmethod
    def _make_basket():
        surf = pygame.Surface((74, 56), pygame.SRCALPHA)
        pygame.draw.arc(surf, (130, 75, 35), (12, 0, 50, 28), 0, math.pi, 4)
        body = pygame.Rect(9, 16, 56, 35)
        pygame.draw.rect(surf, (181, 112, 54), body, border_radius=10)
        pygame.draw.rect(surf, (110, 62, 24), body, width=3, border_radius=10)
        rim = pygame.Rect(5, 13, 64, 11)
        pygame.draw.rect(surf, (205, 132, 68), rim, border_radius=5)
        pygame.draw.rect(surf, (110, 62, 24), rim, width=2, border_radius=5)
        for y in range(28, 48, 7):
            pygame.draw.line(surf, (145, 86, 38), (13, y), (61, y), 2)
        for x in range(18, 60, 12):
            pygame.draw.line(surf, (145, 86, 38), (x, 25), (x, 48), 2)
        return surf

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


class AppleItem(pygame.sprite.Sprite):
    def __init__(self, w, kind, speed):
        super().__init__()
        self.kind = kind
        self.image = self._make_apple(kind)
        self.rect = self.image.get_rect(
            x=random.randint(0, w - self.image.get_width()),
            y=random.randint(-120, -30),
        )
        self.speed = speed

    @staticmethod
    def _make_apple(kind):
        surf = pygame.Surface((36, 36), pygame.SRCALPHA)
        if kind == "bonus":
            main_c, shade_c, hi_c = (72, 205, 85), (42, 145, 55), (165, 245, 170)
        else:
            main_c, shade_c, hi_c = (230, 52, 58), (155, 22, 30), (255, 145, 145)
        pygame.draw.circle(surf, main_c, (14, 21), 10)
        pygame.draw.circle(surf, main_c, (22, 21), 10)
        pygame.draw.circle(surf, shade_c, (14, 21), 10, width=2)
        pygame.draw.circle(surf, shade_c, (22, 21), 10, width=2)
        pygame.draw.circle(surf, hi_c, (12, 17), 3)
        pygame.draw.line(surf, (110, 65, 30), (18, 12), (20, 5), 3)
        pygame.draw.ellipse(surf, (95, 210, 80), (20, 5, 9, 5))
        return surf

    def update(self, w, h):
        self.rect.y += self.speed
        if self.rect.top > h:
            self.rect.x = random.randint(0, w - self.rect.width)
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


class OrbitBackground:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.angle = 0.0
        self.stars = [
            (random.randint(0, w), random.randint(0, h), random.randint(1, 3), random.randint(140, 255))
            for _ in range(70)
        ]

    def update(self):
        self.angle = (self.angle + 0.004) % (2 * math.pi)

    def draw(self, screen):
        screen.fill((14, 16, 36))
        for x, y, r, b in self.stars:
            pygame.draw.circle(screen, (b, b, min(255, b + 25)), (x, y), r)
        cx, cy = self.w // 2, self.h // 2 + 20
        for rad, col in [(130, (48, 62, 105)), (215, (38, 52, 92)), (300, (30, 42, 78))]:
            pygame.draw.circle(screen, col, (cx, cy), rad, width=1)
        pygame.draw.circle(screen, (68, 92, 165), (cx, cy), 42)
        pygame.draw.circle(screen, (95, 125, 205), (cx - 10, cy - 10), 14)
        ring = pygame.Surface((150, 60), pygame.SRCALPHA)
        pygame.draw.ellipse(ring, (140, 175, 245, 130), (5, 15, 140, 30), width=3)
        rot_ring = pygame.transform.rotate(ring, -18)
        screen.blit(rot_ring, rot_ring.get_rect(center=(cx, cy)))
        sx = int(cx + math.cos(self.angle) * 215)
        sy = int(cy + math.sin(self.angle) * 215)
        pygame.draw.circle(screen, (240, 200, 95), (sx, sy), 7)


class Game:
    def __init__(self):
        pygame.mixer.pre_init(44100, -16, 2, 512)
        pygame.init()
        self.w, self.h = 800, 600
        self.screen = pygame.display.set_mode((self.w, self.h))
        pygame.display.set_caption("Корзинка на орбите: яблоки")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("arial", 32, bold=True)
        self.big_font = pygame.font.SysFont("arial", 55, bold=True)
        self.bg = OrbitBackground(self.w, self.h)
        self.score, self.lives, self.game_over = 0, 5, False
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
        self._spawn_entities()

    def _spawn_entities(self):
        for g in (self.all_sprites, self.enemies, self.bonuses, self.bullets):
            g.empty()
        self.player = Player(self.w // 2, self.h - 70, self.all_sprites, self.bullets, self.shoot_sound)
        self.all_sprites.add(self.player)
        for _ in range(4):
            e = AppleItem(self.w, "enemy", random.randint(2, 4))
            self.all_sprites.add(e)
            self.enemies.add(e)
        for _ in range(3):
            b = AppleItem(self.w, "bonus", 3)
            self.all_sprites.add(b)
            self.bonuses.add(b)

    def _save_results(self):
        with open("result.txt", "a", encoding="utf-8") as file:
            file.write(f"{datetime.datetime.now()} | Очки: {self.score}\n")

    def restart(self):
        self.score, self.lives, self.game_over = 0, 5, False
        self._spawn_entities()
        pygame.mixer.music.play(-1)

    def _draw_button(self, rect, color, text):
        pygame.draw.rect(self.screen, color, rect, border_radius=12)
        label = self.font.render(text, True, (255, 255, 255))
        self.screen.blit(label, label.get_rect(center=rect.center))

    def run(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                    pygame.quit()
                    sys.exit()
                if self.game_over and event.type == pygame.MOUSEBUTTONDOWN:
                    if self.restart_button.collidepoint(event.pos):
                        self.restart()
                    if self.exit_button.collidepoint(event.pos):
                        pygame.quit()
                        sys.exit()
            if not self.game_over:
                self.bg.update()
                self.all_sprites.update(self.w, self.h)
                for _ in pygame.sprite.groupcollide(self.enemies, self.bullets, True, True):
                    self.score += 10
                    e = AppleItem(self.w, "enemy", random.randint(3, 6))
                    self.all_sprites.add(e)
                    self.enemies.add(e)
                for _ in pygame.sprite.spritecollide(self.player, self.bonuses, True):
                    self.score += 15
                    b = AppleItem(self.w, "bonus", 3)
                    self.all_sprites.add(b)
                    self.bonuses.add(b)
                for _ in pygame.sprite.spritecollide(self.player, self.enemies, True):
                    self.lives -= 1
                    e = AppleItem(self.w, "enemy", random.randint(3, 6))
                    self.all_sprites.add(e)
                    self.enemies.add(e)
                    if self.lives <= 0:
                        self.game_over = True
                        pygame.mixer.music.stop()
                        self._save_results()
            self.bg.draw(self.screen)
            self.all_sprites.draw(self.screen)
            self.screen.blit(self.font.render(f"Очки: {self.score}  Жизни: {self.lives}", True, (255, 255, 255)), (15, 15))
            if self.game_over:
                self.bg.draw(self.screen)
                title = self.big_font.render("GAME OVER!", True, (255, 60, 60))
                self.screen.blit(title, title.get_rect(center=(400, 200)))
                score_text = self.font.render(f"Твои очки: {self.score}", True, (255, 255, 255))
                self.screen.blit(score_text, score_text.get_rect(center=(400, 280)))
                self.restart_button = pygame.Rect(250, 350, 300, 60)
                self.exit_button = pygame.Rect(250, 440, 300, 60)
                self._draw_button(self.restart_button, (120, 65, 200), "ИГРАТЬ СНОВА")
                self._draw_button(self.exit_button, (80, 80, 100), "ВЫЙТИ")
            pygame.display.flip()
            self.clock.tick(60)


if __name__ == "__main__":
    Game().run()
