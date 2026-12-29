#!/usr/bin/env python3
"""
CYBER ASSAULT - Advanced Python Game
עם וידאו, אפקטים מתקדמים, ופיזיקה
"""

import pygame
import pygame_menu
import random
import math
import sys
from dataclasses import dataclass
from typing import List, Tuple
import os

# Initialize Pygame
pygame.init()
pygame.mixer.init()

# Constants
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
FPS = 60

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
CYAN = (0, 255, 255)
MAGENTA = (255, 0, 255)
YELLOW = (255, 255, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 100, 255)

@dataclass
class Particle:
    x: float
    y: float
    vx: float
    vy: float
    life: float
    color: Tuple[int, int, int]
    size: float

class Player:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = 50
        self.height = 50
        self.speed = 7
        self.health = 100
        self.max_health = 100
        self.energy = 100
        self.max_energy = 100
        self.angle = 0
        self.vx = 0
        self.vy = 0
        self.dash_cooldown = 0
        self.invulnerable = 0
        self.weapon_type = 0
        self.level = 1
        self.xp = 0
        
    def update(self, keys):
        # Movement with momentum
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.vx = max(self.vx - 1, -self.speed)
        elif keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.vx = min(self.vx + 1, self.speed)
        else:
            self.vx *= 0.85
            
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.vy = max(self.vy - 1, -self.speed)
        elif keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.vy = min(self.vy + 1, self.speed)
        else:
            self.vy *= 0.85
            
        # Dash
        if keys[pygame.K_SPACE] and self.dash_cooldown <= 0 and self.energy >= 20:
            mouse_x, mouse_y = pygame.mouse.get_pos()
            angle = math.atan2(mouse_y - self.y, mouse_x - self.x)
            self.vx += math.cos(angle) * 15
            self.vy += math.sin(angle) * 15
            self.dash_cooldown = 30
            self.energy -= 20
            self.invulnerable = 15
            
        self.x += self.vx
        self.y += self.vy
        
        # Boundaries
        self.x = max(25, min(SCREEN_WIDTH - 25, self.x))
        self.y = max(25, min(SCREEN_HEIGHT - 25, self.y))
        
        # Cooldowns
        if self.dash_cooldown > 0:
            self.dash_cooldown -= 1
        if self.invulnerable > 0:
            self.invulnerable -= 1
            
        # Energy regen
        self.energy = min(self.max_energy, self.energy + 0.3)
        
        # Mouse angle
        mouse_x, mouse_y = pygame.mouse.get_pos()
        self.angle = math.atan2(mouse_y - self.y, mouse_x - self.x)
        
    def draw(self, screen):
        if self.invulnerable > 0 and self.invulnerable % 4 < 2:
            return
            
        # Draw player ship
        points = []
        ship_points = [
            (30, 0), (10, 20), (-20, 20), (-20, -20), (10, -20)
        ]
        
        for px, py in ship_points:
            rot_x = px * math.cos(self.angle) - py * math.sin(self.angle)
            rot_y = px * math.sin(self.angle) + py * math.cos(self.angle)
            points.append((self.x + rot_x, self.y + rot_y))
            
        # Glow effect
        for i in range(3):
            glow_surf = pygame.Surface((100, 100), pygame.SRCALPHA)
            pygame.draw.circle(glow_surf, (*CYAN, 20), (50, 50), 40 - i * 10)
            screen.blit(glow_surf, (self.x - 50, self.y - 50))
            
        pygame.draw.polygon(screen, CYAN, points, 0)
        pygame.draw.polygon(screen, WHITE, points, 2)
        
        # Engine trail
        trail_x = self.x - math.cos(self.angle) * 30
        trail_y = self.y - math.sin(self.angle) * 30
        for i in range(5):
            alpha = 255 - i * 50
            size = 8 - i
            trail_surf = pygame.Surface((size * 2, size * 2), pygame.SRCALPHA)
            pygame.draw.circle(trail_surf, (*CYAN, alpha), (size, size), size)
            screen.blit(trail_surf, (trail_x - size - i * 5 * math.cos(self.angle), 
                                     trail_y - size - i * 5 * math.sin(self.angle)))

class Bullet:
    def __init__(self, x, y, angle, weapon_type=0):
        self.x = x
        self.y = y
        self.angle = angle
        self.weapon_type = weapon_type
        self.speed = 15
        self.damage = 25
        self.alive = True
        
        if weapon_type == 0:  # Normal
            self.color = CYAN
            self.size = 4
        elif weapon_type == 1:  # Spread
            self.color = YELLOW
            self.size = 3
            self.damage = 15
        elif weapon_type == 2:  # Laser
            self.color = MAGENTA
            self.size = 6
            self.damage = 40
            self.speed = 20
            
    def update(self):
        self.x += math.cos(self.angle) * self.speed
        self.y += math.sin(self.angle) * self.speed
        
        if (self.x < 0 or self.x > SCREEN_WIDTH or 
            self.y < 0 or self.y > SCREEN_HEIGHT):
            self.alive = False
            
    def draw(self, screen):
        # Bullet with glow
        glow_surf = pygame.Surface((30, 30), pygame.SRCALPHA)
        pygame.draw.circle(glow_surf, (*self.color, 100), (15, 15), 10)
        screen.blit(glow_surf, (self.x - 15, self.y - 15))
        
        pygame.draw.circle(screen, WHITE, (int(self.x), int(self.y)), self.size)
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), self.size - 1)

class Enemy:
    def __init__(self, x, y, enemy_type=0):
        self.x = x
        self.y = y
        self.enemy_type = enemy_type
        self.angle = 0
        self.alive = True
        self.shoot_cooldown = 0
        
        if enemy_type == 0:  # Basic
            self.health = 50
            self.max_health = 50
            self.speed = 2
            self.size = 20
            self.color = RED
            self.points = 10
        elif enemy_type == 1:  # Fast
            self.health = 30
            self.max_health = 30
            self.speed = 4
            self.size = 15
            self.color = YELLOW
            self.points = 15
        elif enemy_type == 2:  # Tank
            self.health = 150
            self.max_health = 150
            self.speed = 1
            self.size = 35
            self.color = MAGENTA
            self.points = 30
            
    def update(self, player_x, player_y):
        # Move toward player
        self.angle = math.atan2(player_y - self.y, player_x - self.x)
        self.x += math.cos(self.angle) * self.speed
        self.y += math.sin(self.angle) * self.speed
        
        if self.shoot_cooldown > 0:
            self.shoot_cooldown -= 1
            
    def draw(self, screen):
        # Enemy with glow
        glow_surf = pygame.Surface((self.size * 3, self.size * 3), pygame.SRCALPHA)
        pygame.draw.circle(glow_surf, (*self.color, 50), 
                          (self.size * 1.5, self.size * 1.5), self.size * 1.5)
        screen.blit(glow_surf, (self.x - self.size * 1.5, self.y - self.size * 1.5))
        
        # Main body
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), self.size)
        pygame.draw.circle(screen, WHITE, (int(self.x), int(self.y)), self.size, 2)
        
        # Health bar
        bar_width = self.size * 2
        bar_height = 5
        health_percent = self.health / self.max_health
        pygame.draw.rect(screen, RED, 
                        (self.x - bar_width/2, self.y - self.size - 10, bar_width, bar_height))
        pygame.draw.rect(screen, GREEN, 
                        (self.x - bar_width/2, self.y - self.size - 10, 
                         bar_width * health_percent, bar_height))

class Boss(Enemy):
    def __init__(self, x, y):
        super().__init__(x, y, 2)
        self.health = 1000
        self.max_health = 1000
        self.speed = 1.5
        self.size = 60
        self.color = MAGENTA
        self.points = 500
        self.pattern = 0
        self.pattern_timer = 0
        
    def update(self, player_x, player_y):
        self.pattern_timer += 1
        
        if self.pattern_timer > 120:
            self.pattern = (self.pattern + 1) % 3
            self.pattern_timer = 0
            
        if self.pattern == 0:  # Chase
            super().update(player_x, player_y)
        elif self.pattern == 1:  # Circle
            self.angle += 0.05
            self.x += math.cos(self.angle) * self.speed * 2
            self.y += math.sin(self.angle) * self.speed * 2
        elif self.pattern == 2:  # Strafe
            angle_to_player = math.atan2(player_y - self.y, player_x - self.x)
            self.x += math.cos(angle_to_player + math.pi/2) * self.speed * 2
            self.y += math.sin(angle_to_player + math.pi/2) * self.speed * 2
            
        # Keep in bounds
        self.x = max(100, min(SCREEN_WIDTH - 100, self.x))
        self.y = max(100, min(SCREEN_HEIGHT - 100, self.y))

class ParticleSystem:
    def __init__(self):
        self.particles: List[Particle] = []
        
    def add_explosion(self, x, y, color, count=20):
        for _ in range(count):
            angle = random.uniform(0, math.pi * 2)
            speed = random.uniform(2, 8)
            self.particles.append(Particle(
                x=x, y=y,
                vx=math.cos(angle) * speed,
                vy=math.sin(angle) * speed,
                life=1.0,
                color=color,
                size=random.uniform(2, 6)
            ))
            
    def update(self):
        for p in self.particles:
            p.x += p.vx
            p.y += p.vy
            p.life -= 0.02
            p.vx *= 0.98
            p.vy *= 0.98
            
        self.particles = [p for p in self.particles if p.life > 0]
        
    def draw(self, screen):
        for p in self.particles:
            alpha = int(255 * p.life)
            surf = pygame.Surface((int(p.size * 2), int(p.size * 2)), pygame.SRCALPHA)
            pygame.draw.circle(surf, (*p.color, alpha), 
                             (int(p.size), int(p.size)), int(p.size))
            screen.blit(surf, (p.x - p.size, p.y - p.size))

class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("🎮 CYBER ASSAULT 🎮")
        self.clock = pygame.time.Clock()
        self.font_large = pygame.font.Font(None, 72)
        self.font_medium = pygame.font.Font(None, 48)
        self.font_small = pygame.font.Font(None, 32)
        
        self.player = Player(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        self.bullets: List[Bullet] = []
        self.enemies: List[Enemy] = []
        self.particles = ParticleSystem()
        self.boss = None
        
        self.score = 0
        self.wave = 1
        self.kills = 0
        self.shoot_cooldown = 0
        self.spawn_timer = 0
        self.game_state = "playing"
        
        # Background stars
        self.stars = [(random.randint(0, SCREEN_WIDTH), 
                       random.randint(0, SCREEN_HEIGHT),
                       random.uniform(1, 3)) for _ in range(200)]
        
    def show_intro_screen(self):
        """Show animated intro screen"""
        intro_time = 0
        while intro_time < 180:  # 3 seconds at 60 FPS
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return False
                if event.type == pygame.KEYDOWN:
                    return True
                    
            self.screen.fill(BLACK)
            
            # Animated title
            scale = 1 + math.sin(intro_time * 0.1) * 0.1
            alpha = min(255, intro_time * 3)
            
            title = self.font_large.render("CYBER ASSAULT", True, CYAN)
            title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 100))
            
            # Glow effect
            for i in range(5):
                glow_surf = pygame.Surface((title_rect.width + 40, title_rect.height + 40), pygame.SRCALPHA)
                glow_title = self.font_large.render("CYBER ASSAULT", True, (*CYAN, alpha // (i + 1)))
                glow_rect = glow_title.get_rect(center=(glow_surf.get_width() // 2, glow_surf.get_height() // 2))
                glow_surf.blit(glow_title, glow_rect)
                self.screen.blit(glow_surf, (title_rect.x - 20, title_rect.y - 20))
                
            self.screen.blit(title, title_rect)
            
            # Subtitle
            if intro_time > 60:
                subtitle = self.font_small.render("Press any key to start", True, WHITE)
                subtitle_rect = subtitle.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50))
                if (intro_time // 20) % 2:
                    self.screen.blit(subtitle, subtitle_rect)
            
            pygame.display.flip()
            self.clock.tick(FPS)
            intro_time += 1
            
        return True
        
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return False
                if event.key == pygame.K_1:
                    self.player.weapon_type = 0
                if event.key == pygame.K_2:
                    self.player.weapon_type = 1
                if event.key == pygame.K_3:
                    self.player.weapon_type = 2
        return True
        
    def update(self):
        keys = pygame.key.get_pressed()
        self.player.update(keys)
        
        # Shooting
        if pygame.mouse.get_pressed()[0] and self.shoot_cooldown <= 0:
            if self.player.weapon_type == 0:  # Normal
                self.bullets.append(Bullet(self.player.x, self.player.y, self.player.angle, 0))
                self.shoot_cooldown = 10
            elif self.player.weapon_type == 1:  # Spread
                for i in range(-2, 3):
                    angle = self.player.angle + i * 0.2
                    self.bullets.append(Bullet(self.player.x, self.player.y, angle, 1))
                self.shoot_cooldown = 20
            elif self.player.weapon_type == 2:  # Laser
                self.bullets.append(Bullet(self.player.x, self.player.y, self.player.angle, 2))
                self.shoot_cooldown = 30
                
        if self.shoot_cooldown > 0:
            self.shoot_cooldown -= 1
            
        # Update bullets
        for bullet in self.bullets:
            bullet.update()
        self.bullets = [b for b in self.bullets if b.alive]
        
        # Spawn enemies
        self.spawn_timer += 1
        if self.spawn_timer > max(60 - self.wave * 2, 20) and len(self.enemies) < 10:
            x = random.choice([0, SCREEN_WIDTH])
            y = random.randint(0, SCREEN_HEIGHT)
            enemy_type = random.choices([0, 1, 2], weights=[60, 30, 10])[0]
            self.enemies.append(Enemy(x, y, enemy_type))
            self.spawn_timer = 0
            
        # Spawn boss
        if self.kills > 0 and self.kills % 25 == 0 and self.boss is None:
            self.boss = Boss(SCREEN_WIDTH // 2, 100)
            
        # Update enemies
        for enemy in self.enemies:
            enemy.update(self.player.x, self.player.y)
            
            # Enemy shooting
            if enemy.shoot_cooldown <= 0 and random.random() < 0.01:
                # Simple enemy bullets (not implemented for now)
                enemy.shoot_cooldown = 60
                
        # Update boss
        if self.boss:
            self.boss.update(self.player.x, self.player.y)
            if self.boss.health <= 0:
                self.particles.add_explosion(self.boss.x, self.boss.y, MAGENTA, 50)
                self.score += self.boss.points
                self.boss = None
                self.wave += 1
                
        # Collision detection
        for bullet in self.bullets:
            # Bullet vs enemies
            for enemy in self.enemies:
                dx = bullet.x - enemy.x
                dy = bullet.y - enemy.y
                dist = math.sqrt(dx*dx + dy*dy)
                
                if dist < enemy.size + bullet.size:
                    enemy.health -= bullet.damage
                    bullet.alive = False
                    self.particles.add_explosion(enemy.x, enemy.y, enemy.color, 5)
                    
                    if enemy.health <= 0:
                        self.particles.add_explosion(enemy.x, enemy.y, enemy.color, 20)
                        self.score += enemy.points
                        self.kills += 1
                        self.player.xp += enemy.points
                        enemy.alive = False
                        
            # Bullet vs boss
            if self.boss:
                dx = bullet.x - self.boss.x
                dy = bullet.y - self.boss.y
                dist = math.sqrt(dx*dx + dy*dy)
                
                if dist < self.boss.size + bullet.size:
                    self.boss.health -= bullet.damage
                    bullet.alive = False
                    self.particles.add_explosion(self.boss.x, self.boss.y, MAGENTA, 5)
                    
        # Player collision with enemies
        if self.player.invulnerable <= 0:
            for enemy in self.enemies:
                dx = self.player.x - enemy.x
                dy = self.player.y - enemy.y
                dist = math.sqrt(dx*dx + dy*dy)
                
                if dist < enemy.size + 25:
                    self.player.health -= 20
                    self.player.invulnerable = 60
                    self.particles.add_explosion(self.player.x, self.player.y, RED, 15)
                    enemy.alive = False
                    
            if self.boss:
                dx = self.player.x - self.boss.x
                dy = self.player.y - self.boss.y
                dist = math.sqrt(dx*dx + dy*dy)
                
                if dist < self.boss.size + 25:
                    self.player.health -= 30
                    self.player.invulnerable = 60
                    self.particles.add_explosion(self.player.x, self.player.y, RED, 20)
                    
        # Remove dead enemies
        self.enemies = [e for e in self.enemies if e.alive]
        
        # Update particles
        self.particles.update()
        
        # Check game over
        if self.player.health <= 0:
            self.game_state = "game_over"
            
    def draw_background(self):
        self.screen.fill(BLACK)
        
        # Animated stars
        for i, (x, y, size) in enumerate(self.stars):
            brightness = int(128 + 127 * math.sin(pygame.time.get_ticks() * 0.001 + i))
            pygame.draw.circle(self.screen, (brightness, brightness, brightness), 
                             (int(x), int(y)), int(size))
            
        # Grid effect
        for i in range(0, SCREEN_WIDTH, 50):
            pygame.draw.line(self.screen, (0, 50, 50), (i, 0), (i, SCREEN_HEIGHT), 1)
        for i in range(0, SCREEN_HEIGHT, 50):
            pygame.draw.line(self.screen, (0, 50, 50), (0, i), (SCREEN_WIDTH, i), 1)
            
    def draw_hud(self):
        # Score
        score_text = self.font_medium.render(f"SCORE: {self.score}", True, CYAN)
        self.screen.blit(score_text, (20, 20))
        
        # Wave
        wave_text = self.font_small.render(f"WAVE: {self.wave}", True, CYAN)
        self.screen.blit(wave_text, (20, 70))
        
        # Kills
        kills_text = self.font_small.render(f"KILLS: {self.kills}", True, CYAN)
        self.screen.blit(kills_text, (20, 105))
        
        # Health bar
        bar_width = 300
        bar_height = 25
        health_percent = self.player.health / self.player.max_health
        pygame.draw.rect(self.screen, RED, (SCREEN_WIDTH - bar_width - 20, 20, bar_width, bar_height))
        pygame.draw.rect(self.screen, GREEN, (SCREEN_WIDTH - bar_width - 20, 20, 
                                              bar_width * health_percent, bar_height))
        pygame.draw.rect(self.screen, WHITE, (SCREEN_WIDTH - bar_width - 20, 20, bar_width, bar_height), 2)
        
        health_text = self.font_small.render(f"HP: {int(self.player.health)}", True, WHITE)
        self.screen.blit(health_text, (SCREEN_WIDTH - bar_width - 10, 23))
        
        # Energy bar
        energy_percent = self.player.energy / self.player.max_energy
        pygame.draw.rect(self.screen, (0, 50, 100), (SCREEN_WIDTH - bar_width - 20, 55, bar_width, 15))
        pygame.draw.rect(self.screen, CYAN, (SCREEN_WIDTH - bar_width - 20, 55, 
                                            bar_width * energy_percent, 15))
        pygame.draw.rect(self.screen, WHITE, (SCREEN_WIDTH - bar_width - 20, 55, bar_width, 15), 2)
        
        # Weapon indicator
        weapons = ["PLASMA", "SPREAD", "LASER"]
        weapon_text = self.font_small.render(f"WEAPON: {weapons[self.player.weapon_type]} (1-3)", 
                                            True, YELLOW)
        self.screen.blit(weapon_text, (20, SCREEN_HEIGHT - 50))
        
        # Boss health bar
        if self.boss:
            boss_bar_width = 600
            boss_bar_height = 30
            boss_health_percent = self.boss.health / self.boss.max_health
            
            pygame.draw.rect(self.screen, RED, (SCREEN_WIDTH // 2 - boss_bar_width // 2, 100, 
                                               boss_bar_width, boss_bar_height))
            pygame.draw.rect(self.screen, MAGENTA, (SCREEN_WIDTH // 2 - boss_bar_width // 2, 100, 
                                                   boss_bar_width * boss_health_percent, boss_bar_height))
            pygame.draw.rect(self.screen, WHITE, (SCREEN_WIDTH // 2 - boss_bar_width // 2, 100, 
                                                 boss_bar_width, boss_bar_height), 3)
            
            boss_text = self.font_medium.render("⚠️ BOSS ⚠️", True, MAGENTA)
            boss_rect = boss_text.get_rect(center=(SCREEN_WIDTH // 2, 80))
            self.screen.blit(boss_text, boss_rect)
            
    def draw(self):
        self.draw_background()
        
        # Draw particles
        self.particles.draw(self.screen)
        
        # Draw game objects
        self.player.draw(self.screen)
        
        for bullet in self.bullets:
            bullet.draw(self.screen)
            
        for enemy in self.enemies:
            enemy.draw(self.screen)
            
        if self.boss:
            self.boss.draw(self.screen)
            
        self.draw_hud()
        
        pygame.display.flip()
        
    def game_over_screen(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
                        return True
                    if event.key == pygame.K_ESCAPE:
                        return False
                        
            self.draw_background()
            
            # Game over text
            game_over_text = self.font_large.render("GAME OVER", True, RED)
            game_over_rect = game_over_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 100))
            self.screen.blit(game_over_text, game_over_rect)
            
            # Stats
            score_text = self.font_medium.render(f"Final Score: {self.score}", True, CYAN)
            score_rect = score_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            self.screen.blit(score_text, score_rect)
            
            wave_text = self.font_medium.render(f"Wave Reached: {self.wave}", True, CYAN)
            wave_rect = wave_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50))
            self.screen.blit(wave_text, wave_rect)
            
            kills_text = self.font_medium.render(f"Total Kills: {self.kills}", True, CYAN)
            kills_rect = kills_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 100))
            self.screen.blit(kills_text, kills_rect)
            
            # Restart prompt
            restart_text = self.font_small.render("Press ENTER to restart or ESC to quit", True, WHITE)
            restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 180))
            self.screen.blit(restart_text, restart_rect)
            
            pygame.display.flip()
            self.clock.tick(FPS)
        
    def run(self):
        # Show intro
        if not self.show_intro_screen():
            return
            
        running = True
        while running:
            if self.game_state == "playing":
                if not self.handle_events():
                    break
                    
                self.update()
                self.draw()
                self.clock.tick(FPS)
                
            elif self.game_state == "game_over":
                restart = self.game_over_screen()
                if restart:
                    self.__init__()  # Reset game
                else:
                    break
                    
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    game = Game()
    game.run()
