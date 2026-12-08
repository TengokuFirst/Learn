import pygame
import math
import sys

# Инициализация
pygame.init()
WIDTH, HEIGHT = 1000, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mini Dota 2D на Python")
clock = pygame.time.Clock()

# Цвета
BG_COLOR = (34, 40, 49)
LANE_COLOR = (57, 62, 70)
RADIANT_COLOR = (0, 173, 181)    # Синие (вы)
DIRE_COLOR = (238, 82, 83)       # Красные (враги)
GOLD = (255, 215, 0)
WHITE = (255, 255, 255)

font = pygame.font.SysFont("Arial", 18, bold=True)

class Unit:
    def __init__(self, x, y, team, hp, damage, speed, radius, attack_range, is_building=False):
        self.x = x
        self.y = y
        self.team = team  # "radiant" или "dire"
        self.max_hp = hp
        self.hp = hp
        self.damage = damage
        self.speed = speed
        self.radius = radius
        self.attack_range = attack_range
        self.is_building = is_building
        self.attack_cooldown = 0
        self.target_pos = (x, y)

    def distance_to(self, other):
        return math.hypot(self.x - other.x, self.y - other.y)

    def move_towards(self, tx, ty):
        if self.is_building:
            return
        dx, dy = tx - self.x, ty - self.y
        dist = math.hypot(dx, dy)
        if dist > self.speed:
            self.x += (dx / dist) * self.speed
            self.y += (dy / dist) * self.speed

    def draw(self, surface):
        color = RADIANT_COLOR if self.team == "radiant" else DIRE_COLOR
        if self.is_building:
            rect = pygame.Rect(self.x - self.radius, self.y - self.radius, self.radius * 2, self.radius * 2)
            pygame.draw.rect(surface, color, rect)
        else:
            pygame.draw.circle(surface, color, (int(self.x), int(self.y)), self.radius)

        # Полоска здоровья
        hp_ratio = max(0, self.hp / self.max_hp)
        bar_w = self.radius * 2
        pygame.draw.rect(surface, (100, 0, 0), (self.x - self.radius, self.y - self.radius - 12, bar_w, 5))
        pygame.draw.rect(surface, (0, 255, 0), (self.x - self.radius, self.y - self.radius - 12, bar_w * hp_ratio, 5))

class Projectile:
    def __init__(self, x, y, tx, ty, team, damage):
        self.x = x
        self.y = y
        self.team = team
        self.damage = damage
        self.speed = 9
        dx, dy = tx - x, ty - y
        dist = math.hypot(dx, dy) or 1
        self.vx = (dx / dist) * self.speed
        self.vy = (dy / dist) * self.speed
        self.alive = True

    def update(self, enemies):
        self.x += self.vx
        self.y += self.vy
        if not (0 <= self.x <= WIDTH and 0 <= self.y <= HEIGHT):
            self.alive = False
            return
        for enemy in enemies:
            if math.hypot(self.x - enemy.x, self.y - enemy.y) < enemy.radius + 6:
                enemy.hp -= self.damage
                self.alive = False
                break

    def draw(self, surface):
        pygame.draw.circle(surface, GOLD, (int(self.x), int(self.y)), 6)

# Создание объектов
hero = Unit(150, HEIGHT // 2, "radiant", hp=500, damage=35, speed=3.5, radius=18, attack_range=80)
radiant_tower = Unit(220, HEIGHT // 2, "radiant", hp=800, damage=40, speed=0, radius=22, attack_range=150, is_building=True)
radiant_throne = Unit(70, HEIGHT // 2, "radiant", hp=1500, damage=0, speed=0, radius=30, attack_range=0, is_building=True)

dire_tower = Unit(780, HEIGHT // 2, "dire", hp=800, damage=40, speed=0, radius=22, attack_range=150, is_building=True)
dire_throne = Unit(930, HEIGHT // 2, "dire", hp=1500, damage=0, speed=0, radius=30, attack_range=0, is_building=True)

units = [hero, radiant_tower, radiant_throne, dire_tower, dire_throne]
projectiles = []
creep_timer = 0
q_cooldown = 0
game_over = None

def spawn_creeps():
    for offset in [-25, 0, 25]:
        units.append(Unit(120, HEIGHT // 2 + offset, "radiant", hp=120, damage=12, speed=1.5, radius=10, attack_range=40))
        units.append(Unit(880, HEIGHT // 2 + offset, "dire", hp=120, damage=12, speed=1.5, radius=10, attack_range=40))

spawn_creeps()

# Главный игровой цикл
while True:
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if not game_over:
            # ПКМ — идти
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 3:
                hero.target_pos = event.pos

            # ЛКМ — атака ближайшего врага
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                enemies = [u for u in units if u.team == "dire"]
                for e in enemies:
                    if hero.distance_to(e) <= hero.attack_range and hero.attack_cooldown <= 0:
                        e.hp -= hero.damage
                        hero.attack_cooldown = 35
                        break

            # Клавиша Q — выстрел способностью
            if event.type == pygame.KEYDOWN and event.key == pygame.K_q and q_cooldown <= 0:
                mx, my = pygame.mouse.get_pos()
                projectiles.append(Projectile(hero.x, hero.y, mx, my, "radiant", 90))
                q_cooldown = 120  # 2 секунды

    if not game_over:
        # Спавн крипов каждые 10 секунд
        creep_timer += 1
        if creep_timer >= 600:
            spawn_creeps()
            creep_timer = 0

        if q_cooldown > 0:
            q_cooldown -= 1

        # Логика всех юнитов
        for u in units:
            if u.attack_cooldown > 0:
                u.attack_cooldown -= 1

            if u == hero:
                u.move_towards(*u.target_pos)
                continue

            # ИИ для крипов и башен
            enemies = [other for other in units if other.team != u.team]
            if not enemies:
                continue
            closest = min(enemies, key=lambda e: u.distance_to(e))

            if u.distance_to(closest) <= u.attack_range:
                if u.attack_cooldown <= 0 and u.damage > 0:
                    closest.hp -= u.damage
                    u.attack_cooldown = 50
            else:
                goal_x = 930 if u.team == "radiant" else 70
                u.move_towards(goal_x, HEIGHT // 2)

        # Обновление снарядов
        dire_units = [u for u in units if u.team == "dire"]
        for p in projectiles:
            p.update(dire_units)
        projectiles = [p for p in projectiles if p.alive]

        # Удаление погибших и проверка победы
        units = [u for u in units if u.hp > 0]
        if radiant_throne not in units or hero not in units:
            game_over = "ПОРАЖЕНИЕ!"
        elif dire_throne not in units:
            game_over = "ПОБЕДА!"

    # Отрисовка
    screen.fill(BG_COLOR)
    pygame.draw.rect(screen, LANE_COLOR, (0, HEIGHT // 2 - 60, WIDTH, 120))

    for u in units:
        u.draw(screen)
    for p in projectiles:
        p.draw(screen)

    # Интерфейс
    cd_text = f"Q: Готово" if q_cooldown == 0 else f"Q: {q_cooldown / 60:.1f}с"
    hud = font.render(f"HP Героя: {max(0, hero.hp)} | {cd_text} | ПКМ: Идти, ЛКМ: Атака, Q: Скилл", True, WHITE)
    screen.blit(hud, (15, 15))

    if game_over:
        end_text = font.render(game_over, True, GOLD)
        screen.blit(end_text, (WIDTH // 2 - 50, 60))

    pygame.display.flip()