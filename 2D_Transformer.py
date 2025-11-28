import pygame
import sys
import math
import random
from enum import Enum
from typing import Dict, Any, Callable

# Инициализация Pygame
pygame.init()

# Настройки экрана
WIDTH, HEIGHT = 1000, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("2D Платформер с Физикой Материалов")

# Цвета
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 120, 255)
GREEN = (0, 200, 100)
BROWN = (150, 100, 50)
ICE_BLUE = (200, 230, 255)
SAND_YELLOW = (240, 220, 130)
RUBBER_DARK = (50, 50, 50)
GEL_PURPLE = (180, 100, 200)
RED = (255, 0, 0)
MUD_BROWN = (101, 67, 33)
WATER_BLUE = (65, 105, 225)
GRASS_GREEN = (100, 200, 100)
METAL_GRAY = (150, 150, 150)
LAVA_RED = (255, 100, 0)

# Увеличим размер уровня
LEVEL_WIDTH = 4000
LEVEL_HEIGHT = 1000


# Enum для материалов
class MaterialType(Enum):
    NORMAL = "normal"
    ICE = "ice"
    SAND = "sand"
    RUBBER = "rubber"
    GEL = "gel"
    MUD = "mud"
    WATER = "water"
    GRASS = "grass"
    METAL = "metal"
    LAVA = "lava"
    AIR = "air"


# Класс для свойств материала
class MaterialProperties:
    def __init__(self, friction: float, bounce: float, color: tuple,
                 gravity_multiplier: float = 1.0, speed_multiplier: float = 1.0,
                 jump_multiplier: float = 1.0, damage: int = 0):
        self.friction = friction
        self.bounce = bounce
        self.color = color
        self.gravity_multiplier = gravity_multiplier
        self.speed_multiplier = speed_multiplier
        self.jump_multiplier = jump_multiplier
        self.damage = damage


# Реестр материалов
class MaterialRegistry:
    def __init__(self):
        self._materials: Dict[MaterialType, MaterialProperties] = {}
        self._texture_drawers: Dict[MaterialType, Callable] = {}
        self._initialize_materials()

    def _initialize_materials(self):
        """Инициализация всех материалов с более заметными значениями"""
        self._materials = {
            MaterialType.NORMAL: MaterialProperties(0.85, 0.0, GREEN),
            MaterialType.ICE: MaterialProperties(0.98, 0.05, ICE_BLUE, speed_multiplier=1.2),
            MaterialType.SAND: MaterialProperties(0.4, 0.0, SAND_YELLOW, speed_multiplier=0.6),
            MaterialType.RUBBER: MaterialProperties(0.6, 0.8, RUBBER_DARK, jump_multiplier=1.1),
            MaterialType.GEL: MaterialProperties(0.7, 0.2, GEL_PURPLE, gravity_multiplier=0.8, jump_multiplier=0.7),
            MaterialType.MUD: MaterialProperties(0.3, 0.0, MUD_BROWN, speed_multiplier=0.5, jump_multiplier=0.6),
            MaterialType.WATER: MaterialProperties(0.8, 0.0, WATER_BLUE, gravity_multiplier=0.4, speed_multiplier=0.7),
            MaterialType.GRASS: MaterialProperties(0.8, 0.2, GRASS_GREEN),
            MaterialType.METAL: MaterialProperties(0.75, 0.1, METAL_GRAY),
            MaterialType.LAVA: MaterialProperties(0.9, 0.0, LAVA_RED, damage=15),
            MaterialType.AIR: MaterialProperties(1.0, 0.0, (0, 0, 0, 0))
        }

        # Регистрация функций отрисовки текстур
        self._texture_drawers = {
            MaterialType.ICE: self._draw_ice_texture,
            MaterialType.SAND: self._draw_sand_texture,
            MaterialType.RUBBER: self._draw_rubber_texture,
            MaterialType.GEL: self._draw_gel_texture,
            MaterialType.MUD: self._draw_mud_texture,
            MaterialType.GRASS: self._draw_grass_texture,
            MaterialType.METAL: self._draw_metal_texture,
            MaterialType.LAVA: self._draw_lava_texture
        }

    def get_properties(self, material_type: MaterialType) -> MaterialProperties:
        """Получить свойства материала"""
        return self._materials.get(material_type, self._materials[MaterialType.NORMAL])

    def draw_texture(self, material_type: MaterialType, screen, x: int, y: int, width: int, height: int):
        """Отрисовать текстуру материала"""
        drawer = self._texture_drawers.get(material_type)
        if drawer:
            drawer(screen, x, y, width, height)

    # Методы отрисовки текстур
    def _draw_ice_texture(self, screen, x: int, y: int, width: int, height: int):
        for i in range(5):
            size = random.randint(5, 15)
            x_pos = x + random.randint(5, width - 5)
            y_pos = y + random.randint(5, height - 5)
            pygame.draw.circle(screen, (255, 255, 255), (x_pos, y_pos), size, 1)

    def _draw_sand_texture(self, screen, x: int, y: int, width: int, height: int):
        for i in range(10):
            size = random.randint(2, 5)
            x_pos = x + random.randint(2, width - 2)
            y_pos = y + random.randint(2, height - 2)
            pygame.draw.circle(screen, (200, 180, 100), (x_pos, y_pos), size)

    def _draw_rubber_texture(self, screen, x: int, y: int, width: int, height: int):
        for i in range(3):
            pygame.draw.line(screen, (30, 30, 30),
                             (x + 10, y + i * 15),
                             (x + width - 10, y + i * 15), 3)

    def _draw_gel_texture(self, screen, x: int, y: int, width: int, height: int):
        for i in range(8):
            size = random.randint(3, 8)
            x_pos = x + random.randint(5, width - 5)
            y_pos = y + random.randint(5, height - 5)
            pygame.draw.circle(screen, (200, 120, 220), (x_pos, y_pos), size)

    def _draw_mud_texture(self, screen, x: int, y: int, width: int, height: int):
        for i in range(15):
            size = random.randint(1, 3)
            x_pos = x + random.randint(2, width - 2)
            y_pos = y + random.randint(2, height - 2)
            pygame.draw.circle(screen, (80, 50, 20), (x_pos, y_pos), size)

    def _draw_grass_texture(self, screen, x: int, y: int, width: int, height: int):
        for i in range(0, width, 10):
            blade_height = random.randint(5, 12)
            pygame.draw.line(screen, (80, 160, 80),
                             (x + i, y + height),
                             (x + i, y + height - blade_height), 2)

    def _draw_metal_texture(self, screen, x: int, y: int, width: int, height: int):
        for i in range(0, width, 15):
            pygame.draw.line(screen, (100, 100, 100),
                             (x + i, y),
                             (x + i, y + height), 1)
        for i in range(0, height, 15):
            pygame.draw.line(screen, (100, 100, 100),
                             (x, y + i),
                             (x + width, y + i), 1)

    def _draw_lava_texture(self, screen, x: int, y: int, width: int, height: int):
        for i in range(5):
            bubble_size = random.randint(3, 8)
            bubble_x = x + random.randint(5, width - 5)
            bubble_y = y + random.randint(5, height - 5)
            pulse = math.sin(pygame.time.get_ticks() * 0.01 + i) * 0.5 + 0.5
            current_size = int(bubble_size * pulse)
            pygame.draw.circle(screen, (255, 200, 100), (bubble_x, bubble_y), current_size)


# Глобальный реестр материалов
material_registry = MaterialRegistry()


class Player:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = 30
        self.height = 50
        self.vel_x = 0
        self.vel_y = 0
        self.jumping = False
        self.on_ground = False
        self.facing_right = True
        self.speed = 5
        self.base_jump_power = 17  # БАЗОВАЯ сила прыжка
        self.jump_power = 12 # Текущая сила прыжка
        self.base_gravity = 0.5
        self.air_resistance = 0.95
        self.color = BLUE
        self.current_material = MaterialType.AIR
        self.water_timer = 0
        self.lava_damage_timer = 0
        self.gel_immersion = 0
        self.on_gel = False
        self.health = 100
        self.min_velocity = 0.1
        self.in_fluid = False

        # Эффекты материалов
        self._material_effects = {
            MaterialType.WATER: self._apply_water_effect,
            MaterialType.LAVA: self._apply_lava_effect,
            MaterialType.SAND: self._apply_sand_effect,
            MaterialType.MUD: self._apply_mud_effect,
            MaterialType.GEL: self._apply_gel_effect,
            MaterialType.RUBBER: self._apply_rubber_effect,
            MaterialType.ICE: self._apply_ice_effect
        }

    def update(self, platforms):
        # Получаем свойства текущего материала
        material_props = material_registry.get_properties(self.current_material)

        # Применяем гравитацию с учетом материала
        self.vel_y += self.base_gravity * material_props.gravity_multiplier

        # Сопротивление воды
        if self.current_material == MaterialType.WATER:
            self.vel_x *= 0.85
            self.vel_y *= 0.9

        # Ограничение максимальной скорости падения
        if self.vel_y > 15:
            self.vel_y = 15

        # Обновление позиции
        self.x += self.vel_x
        self.y += self.vel_y

        # Сброс флагов
        self.on_ground = False
        self.current_material = MaterialType.AIR
        self.on_gel = False
        self.in_fluid = False

        # Проверка столкновений с платформами
        for platform in platforms:
            if self._check_collision(platform):
                self.current_material = platform.material_type

                # ОСОБАЯ ЛОГИКА ДЛЯ ВОДЫ
                if platform.material_type == MaterialType.WATER:
                    self.in_fluid = True
                    continue

                # ГЕЛЬ - твердая поверхность с эффектом погружения
                if platform.material_type == MaterialType.GEL:
                    self.on_gel = True
                    self._resolve_gel_collision(platform)
                else:
                    self._resolve_collision(platform)

        # ПРОВЕРКА: если игрок вышел из жидкости, сбрасываем флаг
        if self.in_fluid and not any(platform.material_type == MaterialType.WATER
                                     and self._check_collision(platform) for platform in platforms):
            self.in_fluid = False
            self.current_material = MaterialType.AIR

        # ВОССТАНОВЛЕНИЕ СИЛЫ ПРЫЖКА ПРИ ВЫХОДЕ ИЗ ГРЯЗИ
        if self.current_material != MaterialType.MUD:
            self.jump_power = self.base_jump_power

        # Применение специальных эффектов материалов ДО трения
        self._apply_material_effects()

        # ПРИМЕНЕНИЕ ТРЕНИЯ С УЧЕТОМ МАТЕРИАЛА
        self._apply_material_friction(material_props)

        # СБРОС ТАЙМЕРОВ КОГДА НЕ В ВОДЕ/ЛАВЕ/ГЕЛЕ
        if self.current_material != MaterialType.WATER:
            self.water_timer = 0
        if self.current_material != MaterialType.LAVA:
            self.lava_damage_timer = 0

        # Ограничение выхода за границы уровня
        self.x = max(0, min(self.x, LEVEL_WIDTH - self.width))
        self.y = max(0, min(self.y, LEVEL_HEIGHT - self.height))

    def _apply_material_friction(self, material_props):
        """Применение трения с учетом особенностей материалов"""
        if not self.on_ground:
            self.vel_x *= self.air_resistance
            return

        # ОСОБЫЕ СЛУЧАИ ДЛЯ КОНКРЕТНЫХ МАТЕРИАЛОВ
        if self.current_material == MaterialType.ICE:
            # ЛЕД: очень низкое трение + инерционное скольжение
            ice_friction = 0.98
            self.vel_x *= ice_friction

            # Медленная остановка на льду
            if abs(self.vel_x) < self.min_velocity:
                self.vel_x = 0

        elif self.current_material == MaterialType.GEL:
            # ГЕЛЬ: трение зависит от глубины погружения
            immersion_factor = self.gel_immersion / 120.0  # 0-1
            gel_friction = 0.9 - (immersion_factor * 0.4)  # От 0.9 до 0.5
            self.vel_x *= gel_friction

        elif self.current_material == MaterialType.SAND:
            # ПЕСОК: высокое трение + дополнительное замедление
            sand_friction = 0.4
            self.vel_x *= sand_friction

        elif self.current_material == MaterialType.MUD:
            # ГРЯЗЬ: очень высокое трение
            mud_friction = 0.3
            self.vel_x *= mud_friction

        elif self.current_material == MaterialType.RUBBER:
            # РЕЗИНА: умеренное трение
            rubber_friction = 0.6
            self.vel_x *= rubber_friction

        else:
            # СТАНДАРТНОЕ ТРЕНИЕ
            self.vel_x *= material_props.friction

    def _check_collision(self, platform) -> bool:
        return (self.x < platform.x + platform.width and
                self.x + self.width > platform.x and
                self.y < platform.y + platform.height and
                self.y + self.height > platform.y)

    def _resolve_collision(self, platform):
        """Разрешение столкновений"""
        dx = (self.x + self.width / 2) - (platform.x + platform.width / 2)
        dy = (self.y + self.height / 2) - (platform.y + platform.height / 2)

        intersect_x = abs(dx) - (self.width + platform.width) / 2
        intersect_y = abs(dy) - (self.height + platform.height) / 2

        if intersect_x < 0 and intersect_y < 0:
            if abs(intersect_x) < abs(intersect_y):
                # Горизонтальное столкновение
                if dx > 0:
                    self.x = platform.x + platform.width
                    self.vel_x = max(0, self.vel_x)
                else:
                    self.x = platform.x - self.width
                    self.vel_x = min(0, self.vel_x)
            else:
                # Вертикальное столкновение
                if dy > 0:
                    self.y = platform.y + platform.height
                    self.vel_y = max(0, self.vel_y)
                else:
                    self.y = platform.y - self.height
                    self.vel_y = 0
                    self.on_ground = True
                    self.jumping = False

    def _resolve_gel_collision(self, platform):
        """Разрешение столкновения с гелем с эффектом погружения"""
        dx = (self.x + self.width / 2) - (platform.x + platform.width / 2)
        dy = (self.y + self.height / 2) - (platform.y + platform.height / 2)

        intersect_x = abs(dx) - (self.width + platform.width) / 2
        intersect_y = abs(dy) - (self.height + platform.height) / 2

        if intersect_x < 0 and intersect_y < 0:
            if abs(intersect_x) < abs(intersect_y):
                # Горизонтальное столкновение
                if dx > 0:
                    self.x = platform.x + platform.width
                    self.vel_x = max(0, self.vel_x)
                else:
                    self.x = platform.x - self.width
                    self.vel_x = min(0, self.vel_x)
            else:
                # Вертикальное столкновение - учитываем погружение
                if dy > 0:
                    self.y = platform.y + platform.height
                    self.vel_y = max(0, self.vel_y)
                    self.gel_immersion = 0  # Сброс погружения при выходе снизу
                else:
                    # Стоим на геле - применяем эффект погружения
                    immersion_depth = self.gel_immersion * 0.3  # Максимальное погружение 30px
                    self.y = platform.y - self.height + immersion_depth
                    self.vel_y = 0
                    self.on_ground = True
                    self.jumping = False

    def _apply_material_effects(self):
        """Применение специальных эффектов материалов"""
        effect = self._material_effects.get(self.current_material)
        if effect:
            effect()

    def _apply_water_effect(self):
        if self.in_fluid:
            self.water_timer += 1

            # Плавучесть в воде
            water_buoyancy = 0.4
            self.vel_y -= water_buoyancy

            if self.water_timer >= 600:
                self.health -= 5
                self.water_timer = 580

    def _apply_lava_effect(self):
        self.lava_damage_timer += 1
        if self.lava_damage_timer >= 30:
            material_props = material_registry.get_properties(self.current_material)
            self.health -= material_props.damage
            self.vel_y = -12
            self.lava_damage_timer = 0

    def _apply_sand_effect(self):
        # Дополнительное визуальное замедление (уже в трении)
        pass

    def _apply_mud_effect(self):
        # ГРЯЗЬ: уменьшаем силу прыжка только когда находимся на грязи
        if self.on_ground and self.current_material == MaterialType.MUD:
            self.jump_power = 8  # Сниженная высота прыжка в грязи

    def _apply_gel_effect(self):
        """Эффект геля - постепенное погружение при стоянии"""
        if self.on_gel and self.on_ground:
            # Стоим на геле - увеличиваем погружение
            if abs(self.vel_x) < 0.5:  # Практически не двигаемся
                self.gel_immersion += 1

                # Ограничиваем максимальное погружение (2 секунды до полного погружения)
                if self.gel_immersion > 120:  # 120 кадров = 2 секунды
                    self.gel_immersion = 120
                    # Полное погружение - смерть
                    self.health = 0

                # Визуальная обратная связь
                if self.gel_immersion % 20 == 0:
                    self.color = (random.randint(150, 200),
                                  random.randint(80, 120),
                                  random.randint(180, 220))
            else:
                # Двигаемся - медленно уменьшаем погружение
                if self.gel_immersion > 0:
                    self.gel_immersion -= 2
        else:
            # Не на геле - сбрасываем погружение
            if self.gel_immersion > 0:
                self.gel_immersion -= 3
            self.color = BLUE

        # Ограничиваем погружение
        self.gel_immersion = max(0, min(120, self.gel_immersion))

    def _apply_rubber_effect(self):
        # Отскок от резины
        if self.on_ground and self.vel_y > 3:
            bounce_power = min(self.vel_y * 0.8, 10)
            self.vel_y = -bounce_power
            self.jumping = True
            self.on_ground = False

    def _apply_ice_effect(self):
        # ЛЕД: дополнительная инерция при движении
        if self.on_ground and abs(self.vel_x) > 2:
            keys = pygame.key.get_pressed()
            if (keys[pygame.K_LEFT] or keys[pygame.K_a]) and self.vel_x > 0:
                self.vel_x -= 0.2
            elif (keys[pygame.K_RIGHT] or keys[pygame.K_d]) and self.vel_x < 0:
                self.vel_x += 0.2

    def jump(self):
        if self.on_ground and not self.jumping:
            material_props = material_registry.get_properties(self.current_material)
            jump_force = self.jump_power * material_props.jump_multiplier

            # Особые случаи прыжка
            if self.current_material == MaterialType.GEL:
                # В геле прыжок сложнее из-за вязкости
                immersion_factor = self.gel_immersion / 120.0
                jump_force *= (0.8 - immersion_factor * 0.3)  # От 0.8 до 0.5
            elif self.current_material == MaterialType.ICE:
                if abs(self.vel_x) > 3:
                    jump_force *= 1.1

            self.vel_y = -jump_force
            self.jumping = True
            self.on_ground = False

    def draw(self, screen, camera_x, camera_y):
        # Определяем цвет игрока в зависимости от материала
        color_map = {
            MaterialType.WATER: (0, 80, 200),
            MaterialType.LAVA: (255, 50, 0),
            MaterialType.ICE: (180, 220, 255),
            MaterialType.GEL: self.color,
        }
        color = color_map.get(self.current_material, BLUE)

        # Визуальный эффект погружения в гель
        draw_height = self.height
        y_offset = 0

        if self.on_gel and self.on_ground:
            # Уменьшаем высоту отрисовки и смещаем вниз при погружении
            immersion_factor = self.gel_immersion / 120.0
            draw_height = self.height * (1.0 - immersion_factor * 0.3)
            y_offset = self.height - draw_height

        # Рисуем игрока с учетом погружения
        rect = pygame.Rect(self.x - camera_x, self.y - camera_y + y_offset,
                           self.width, draw_height)
        pygame.draw.rect(screen, color, rect)

        # Дополнительные визуальные эффекты
        if self.current_material == MaterialType.ICE:
            shine_rect = pygame.Rect(self.x - camera_x + 5, self.y - camera_y + 5, 8, 8)
            pygame.draw.ellipse(screen, (255, 255, 255, 150), shine_rect)

        # Рисуем глаза
        eye_y = self.y - camera_y + 15 + y_offset
        eye_x = self.x - camera_x + (20 if self.facing_right else 10)
        pygame.draw.circle(screen, WHITE, (eye_x, eye_y), 5)
        pygame.draw.circle(screen, BLACK, (eye_x, eye_y), 2)

        # Полоска здоровья
        self._draw_health_bar(screen, camera_x, camera_y)

        # Индикатор погружения в гель
        if self.on_gel and self.gel_immersion > 0:
            # Полоска над игроком показывающая прогресс погружения
            immersion_indicator = pygame.Rect(self.x - camera_x, self.y - camera_y - 20,
                                              self.width, 6)
            pygame.draw.rect(screen, (100, 100, 100), immersion_indicator)

            immersion_level = self.gel_immersion / 120.0
            immersion_width = self.width * immersion_level

            # Цвет меняется от зеленого к красному
            if immersion_level < 0.5:
                color = (0, 255, 0)  # Зеленый
            elif immersion_level < 0.8:
                color = (255, 255, 0)  # Желтый
            else:
                color = (255, 0, 0)  # Красный

            pygame.draw.rect(screen, color,
                             (self.x - camera_x, self.y - camera_y - 20,
                              immersion_width, 6))

            # Текст предупреждения
            if immersion_level > 0.7:
                warning_font = pygame.font.SysFont(None, 20)
                warning_text = warning_font.render("ВЫБИРАЙСЯ!", True, (255, 0, 0))
                screen.blit(warning_text, (self.x - camera_x - 10, self.y - camera_y - 40))

    def _draw_health_bar(self, screen, camera_x, camera_y):
        health_width = 30
        health_height = 4
        health_x = self.x - camera_x
        health_y = self.y - camera_y - 10

        pygame.draw.rect(screen, (255, 0, 0), (health_x, health_y, health_width, health_height))
        pygame.draw.rect(screen, (0, 255, 0),
                         (health_x, health_y, health_width * (self.health / 100), health_height))


class Platform:
    def __init__(self, x, y, width, height, material_type: MaterialType):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.material_type = material_type
        self.properties = material_registry.get_properties(material_type)

    def draw(self, screen, camera_x, camera_y):
        screen_x = self.x - camera_x
        screen_y = self.y - camera_y

        # Особое отображение для воды
        if self.material_type == MaterialType.WATER:
            water_surface = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
            water_surface.fill(self.properties.color)
            screen.blit(water_surface, (screen_x, screen_y))

            # Анимация волн
            for i in range(0, self.width, 20):
                wave_y = math.sin(pygame.time.get_ticks() * 0.01 + i * 0.1) * 3
                pygame.draw.arc(screen, (100, 150, 255),
                                [screen_x + i - 10, screen_y + wave_y, 20, 10],
                                0, math.pi, 2)
        else:
            pygame.draw.rect(screen, self.properties.color,
                             (screen_x, screen_y, self.width, self.height))

        # Отрисовка текстуры
        material_registry.draw_texture(self.material_type, screen, screen_x, screen_y, self.width, self.height)


class Camera:
    def __init__(self):
        self.x = 0
        self.y = 0
        self.target_x = 0
        self.target_y = 0
        self.smoothness = 0.05

    def update(self, target_x, target_y):
        self.target_x = target_x - WIDTH // 2
        self.target_y = target_y - HEIGHT // 2

        if self.target_y > 200:
            self.target_y = 200

        self.x += (self.target_x - self.x) * self.smoothness
        self.y += (self.target_y - self.y) * self.smoothness

        self.x = max(0, min(self.x, LEVEL_WIDTH - WIDTH))
        self.y = max(0, min(self.y, LEVEL_HEIGHT - HEIGHT))


class ParallaxBackground:
    def __init__(self):
        self.layers = []
        for i in range(5):
            layer = {
                "speed": 0.2 + i * 0.2,
                "color": (50 + i * 20, 100 + i * 15, 150 + i * 10),
                "elements": []
            }
            for j in range(10):
                element = {
                    "x": random.randint(0, WIDTH * 3),
                    "y": random.randint(50, HEIGHT - 200),
                    "width": random.randint(50, 200),
                    "height": random.randint(20, 100)
                }
                layer["elements"].append(element)
            self.layers.append(layer)

    def draw(self, screen, camera_x, camera_y):
        screen.fill((100, 150, 255))
        pygame.draw.circle(screen, (255, 255, 100), (WIDTH - 100, 100), 40)

        for layer in self.layers:
            for element in layer["elements"]:
                x_pos = element["x"] - camera_x * layer["speed"]
                y_pos = element["y"] - camera_y * layer["speed"] * 0.5

                if x_pos + element["width"] < 0:
                    element["x"] = WIDTH * 3
                elif x_pos > WIDTH:
                    element["x"] = -element["width"]

                rect = pygame.Rect(x_pos, y_pos, element["width"], element["height"])
                pygame.draw.rect(screen, layer["color"], rect)


# Создание объектов
player = Player(100, 300)
camera = Camera()
background = ParallaxBackground()

# Создание платформ
platforms = [
    Platform(0, HEIGHT - 50, LEVEL_WIDTH, 50, MaterialType.NORMAL),
    Platform(200, 400, 200, 20, MaterialType.ICE),
    Platform(500, 350, 150, 20, MaterialType.SAND),
    Platform(750, 300, 100, 20, MaterialType.RUBBER),
    Platform(900, 250, 80, 60, MaterialType.GEL),
    Platform(1100, 400, 200, 20, MaterialType.MUD),
    Platform(1400, 350, 150, 20, MaterialType.GRASS),
    Platform(1700, 300, 100, 20, MaterialType.METAL),
    Platform(2000, 450, 300, 100, MaterialType.WATER),
    Platform(2400, 400, 200, 20, MaterialType.NORMAL),
    Platform(2700, 350, 150, 20, MaterialType.LAVA),
]

# Основной игровой цикл
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 24)

# Словарь названий материалов
material_names = {
    MaterialType.NORMAL: "обычная поверхность",
    MaterialType.ICE: "лед",
    MaterialType.SAND: "песок",
    MaterialType.RUBBER: "резина",
    MaterialType.GEL: "гель",
    MaterialType.MUD: "грязь",
    MaterialType.WATER: "вода",
    MaterialType.GRASS: "трава",
    MaterialType.METAL: "металл",
    MaterialType.LAVA: "лава",
    MaterialType.AIR: "воздух"
}

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                player.jump()

    # Управление
    keys = pygame.key.get_pressed()
    player.vel_x = 0

    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        player.vel_x = -player.speed
        player.facing_right = False
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        player.vel_x = player.speed
        player.facing_right = True

    # Обновление
    player.update(platforms)
    camera.update(player.x, player.y)

    # Отрисовка
    background.draw(screen, camera.x, camera.y)
    for platform in platforms:
        platform.draw(screen, camera.x, camera.y)
    player.draw(screen, camera.x, camera.y)

    # Интерфейс
    material_text = font.render(f"Материал: {material_names[player.current_material]}", True, WHITE)
    health_text = font.render(f"Здоровье: {player.health}", True, WHITE)
    instructions = font.render("Управление: стрелки/A-D для движения, пробел для прыжка", True, WHITE)

    screen.blit(material_text, (10, 10))
    screen.blit(health_text, (10, 40))
    screen.blit(instructions, (10, HEIGHT - 30))

    pygame.display.flip()
    clock.tick(60)

    if player.health <= 0:
        game_over_text = font.render("ИГРА ОКОНЧЕНА! Нажмите любую клавишу для выхода", True, RED)
        screen.blit(game_over_text, (WIDTH // 2 - 250, HEIGHT // 2))
        pygame.display.flip()
        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type in (pygame.QUIT, pygame.KEYDOWN):
                    waiting = False
                    running = False

pygame.quit()
sys.exit()