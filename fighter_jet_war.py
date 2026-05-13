import pygame
import random
import os

from ship import Ship
from enemy import Enemy
from bullet import Bullet
from missile import Missile
from enemy_bullet import EnemyBullet
from explostion import Explosion
from game_stats import GameStats
from health_pack import HealthPack
from boss_enemy import BossEnemy

pygame.init()
pygame.mixer.init()

WIDTH, HEIGHT = 800, 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))

pygame.display.set_caption(
    'Fighter Jet War'
)

clock = pygame.time.Clock()

font = pygame.font.SysFont(
    None,
    36
)

# =========================================
# 🔊 SOUNDS
# =========================================

shoot_sound = pygame.mixer.Sound(
    'shoot.mp3'
)

explosion_sound = pygame.mixer.Sound(
    'explosion.mp3'
)

damage_sound = pygame.mixer.Sound(
    'damage.mp3'
)

game_on_sound = pygame.mixer.Sound(
    'game_is_on.mp3'
)

# =========================================
# 🌤 BACKGROUND
# =========================================

sky = pygame.image.load(
    os.path.join('space.png')
).convert()

sky = pygame.transform.scale(
    sky,
    (WIDTH, HEIGHT)
)

# =========================================
# 🎮 GAME OBJECTS
# =========================================

stats = GameStats()

ship = Ship(screen, stats)

bullets = pygame.sprite.Group()

missiles = pygame.sprite.Group()

enemies = pygame.sprite.Group()

enemy_bullets = pygame.sprite.Group()

explosions = pygame.sprite.Group()

health_packs = pygame.sprite.Group()

bosses = pygame.sprite.Group()

# =========================================
# 🎮 START + MISSION SYSTEM
# =========================================

game_started = False

show_start_text = False

start_time = 0

mission_complete = False

mission_timer = 0

MAX_LEVEL = 5


# =========================================
# 👾 SPAWN ENEMY
# =========================================

def spawn_enemy():

    enemies.add(
        Enemy(screen)
    )


# 👾 initial enemies
for _ in range(5):

    spawn_enemy()


# =========================================
# 📝 DRAW TEXT
# =========================================

def draw_text(text, x, y):

    img = font.render(
        text,
        True,
        (255, 255, 255)
    )

    screen.blit(img, (x, y))


# =========================================
# 🔄 MAIN LOOP
# =========================================

running = True

while running:

    # 🌤 background
    screen.blit(sky, (0, 0))

    # =========================================
    # 🎮 EVENTS
    # =========================================
    for event in pygame.event.get():

        if event.type == pygame.QUIT:

            running = False

        # ▶ START GAME
        if event.type == pygame.KEYDOWN:

            if (
                event.key == pygame.K_s
                and not game_started
            ):

                game_started = True

                game_on_sound.play()

                start_time = pygame.time.get_ticks()

                show_start_text = True

        # 🎯 GAMEPLAY CONTROLS
        if (
            event.type == pygame.KEYDOWN
            and stats.game_active
            and game_started
            and not mission_complete
        ):

            # 🔫 bullet
            if event.key == pygame.K_SPACE:

                bullets.add(
                    Bullet(screen, ship)
                )

                shoot_sound.play()

            # 🚀 missile
            if event.key == pygame.K_m:

                missiles.add(
                    Missile(screen, ship)
                )

    # =========================================
    # 🎮 START SCREEN
    # =========================================
    if not game_started:

        draw_text(
            'PRESS S TO START THE MATCH',
            160,
            280
        )

        pygame.display.flip()

        clock.tick(60)

        continue

    # =========================================
    # 🚀 MISSION COMPLETE
    # =========================================
    if mission_complete:

        screen.blit(sky, (0, 0))

        # ✈ fly upward
        ship.rect.y -= 5

        ship.draw()

        draw_text(
            f'MISSION {stats.level} COMPLETE',
            180,
            250
        )

        draw_text(
            'MOVING TO NEXT MISSION',
            170,
            300
        )

        # 🚀 next mission
        if ship.rect.bottom < 0:

            mission_complete = False

            stats.level += 1

            stats.enemies_destroyed = 0

            stats.boss_spawned = False

            # 🏆 all missions complete
            if stats.level > MAX_LEVEL:

                stats.game_active = False

            else:

                # ✈ reset ship
                ship.rect.center = (400, 500)

                # 👾 spawn next level enemies
                for _ in range(
                    5 + stats.level
                ):

                    spawn_enemy()

        pygame.display.flip()

        clock.tick(60)

        continue

    # =========================================
    # 🎯 GAME LOGIC
    # =========================================
    if stats.game_active and game_started:

        keys = pygame.key.get_pressed()

        ship.update(keys)

        bullets.update()

        missiles.update()

        enemy_bullets.update()

        explosions.update()

        health_packs.update()

        # 👑 bosses
        for boss in bosses:

            boss.update(ship)

        # =========================================
        # 👾 ENEMY UPDATE
        # =========================================
        for enemy in enemies:

            enemy.update(
                ship,
                stats.score
            )

            # 🔫 enemy shooting
            if random.randint(1, 100) < 2:

                enemy_bullets.add(
                    EnemyBullet(
                        screen,
                        enemy
                    )
                )

        # =========================================
        # 💥 BULLET HIT ENEMY
        # =========================================
        for bullet in bullets.copy():

            hit = pygame.sprite.spritecollide(
                bullet,
                enemies,
                False
            )

            if hit:
               bullet.kill()
               enemy = hit[0]

               # 💥 damage
               dead = enemy.take_damage(1)

               # 💀 enemy destroyed
               if dead:
                  stats.score += 1
                  stats.enemies_destroyed += 1
                  explosion_sound.play()
                  explosions.add(
                  Explosion(
                  enemy.rect.center
                  )
                  )

                  # ❤️ health drop
                  if random.randint(1, 100) <= 25:
                     health_packs.add(
                     HealthPack(
                     screen,
                     enemy.rect.center
                     )
                     )

                   # 👾 respawn
                  if not stats.boss_spawned:
                     spawn_enemy()

        # =========================================
        # 🚀 MISSILE HIT ENEMY
        # =========================================
        missile_hits = pygame.sprite.groupcollide(
            missiles,
            enemies,
            True,
            True
        )

        for missile, hit_enemies in missile_hits.items():

            stats.score += (
                3 * len(hit_enemies)
            )

            stats.enemies_destroyed += len(
                hit_enemies
            )

            explosion_sound.play()

            for enemy in hit_enemies:

                explosions.add(
                    Explosion(
                        enemy.rect.center
                    )
                )

                # ❤️ health drop
                if random.randint(1, 100) <= 25:

                    health_packs.add(
                        HealthPack(
                            screen,
                            enemy.rect.center
                        )
                    )

                # 👾 respawn
                if not stats.boss_spawned:

                    spawn_enemy()

        # =========================================
        # 👑 BOSS SPAWN
        # =========================================
        if (
            stats.enemies_destroyed >= 10
            and not stats.boss_spawned
        ):

            bosses.add(
                BossEnemy(
                    screen,
                    stats.level
                )
            )

            stats.boss_spawned = True

        # =========================================
        # 💥 BULLET HIT BOSS
        # =========================================
        for bullet in bullets.copy():

            boss_hit = pygame.sprite.spritecollide(
                bullet,
                bosses,
                False
            )

            if boss_hit:

                bullet.kill()

                boss = boss_hit[0]

                boss.take_damage(1)

                # 💀 boss dead
                if boss.health <= 0:

                    boss.kill()

                    mission_complete = True

                    mission_timer = pygame.time.get_ticks()

                    stats.health = (
                        stats.max_health
                    )

        # =========================================
        # 🚀 MISSILE HIT BOSS
        # =========================================
        for missile in missiles.copy():

            boss_hit = pygame.sprite.spritecollide(
                missile,
                bosses,
                False
            )

            if boss_hit:

                missile.kill()

                boss = boss_hit[0]

                # 🚀 heavy damage
                boss.take_damage(5)

                explosion_sound.play()

                explosions.add(
                    Explosion(
                        missile.rect.center
                    )
                )

                # 💀 boss dead
                if boss.health <= 0:

                    boss.kill()

                    mission_complete = True

                    mission_timer = pygame.time.get_ticks()

                    stats.health = (
                        stats.max_health
                    )

        # =========================================
        # 💀 ENEMY BULLET HIT PLAYER
        # =========================================
        hit = pygame.sprite.spritecollide(
            ship,
            enemy_bullets,
            True
        )

        if hit:

            damage_sound.play()

            ship.take_damage()

        # =========================================
        # 🔫 BOSS BULLET HIT PLAYER
        # =========================================
        for boss in bosses:

            boss_bullet_hit = pygame.sprite.spritecollide(
                ship,
                boss.bullet_group,
                True
            )

            if boss_bullet_hit:

                damage_sound.play()

                ship.take_damage()

        # =========================================
        # 🔥 BOSS FIRE HIT PLAYER
        # =========================================
        for boss in bosses:

            boss_fire_hit = pygame.sprite.spritecollide(
                ship,
                boss.fire_group,
                True
            )

            if boss_fire_hit:

                damage_sound.play()

                ship.take_damage()

        # =========================================
        # 💥 ENEMY COLLIDE PLAYER
        # =========================================
        hit_player = pygame.sprite.spritecollide(
            ship,
            enemies,
            True
        )

        if hit_player:

            damage_sound.play()

            ship.take_damage()

            spawn_enemy()

        # =========================================
        # ❤️ HEALTH PICKUP
        # =========================================
        picked = pygame.sprite.spritecollide(
            ship,
            health_packs,
            True
        )

        if picked:

            heal_amount = random.choice(
                [1, 2]
            )

            ship.heal(
                heal_amount
            )

        # =========================================
        # 💀 GAME OVER
        # =========================================
        if stats.health <= 0:

            stats.game_active = False

    # =========================================
    # 🎨 DRAW OBJECTS
    # =========================================

    ship.draw()

    bullets.draw(screen)

    missiles.draw(screen)

    enemies.draw(screen)
    # ❤️ enemy health bars
    for enemy in enemies:
        enemy.draw_health_bar()

    enemy_bullets.draw(screen)

    explosions.draw(screen)

    health_packs.draw(screen)

    # 👑 bosses
    for boss in bosses:

        boss.draw()

    # =========================================
    # 📊 UI
    # =========================================

    draw_text(
        f'Score: {stats.score}',
        10,
        10
    )

    draw_text(
        f'Health: {stats.health}',
        10,
        40
    )

    draw_text(
        f'Level: {stats.level}',
        10,
        70
    )

    draw_text(
        f'Enemies: {stats.enemies_destroyed}/100',
        10,
        100
    )

    # =========================================
    # 🎮 GAME START MESSAGE
    # =========================================
    if show_start_text:

        draw_text(
            'GAME IS ON',
            290,
            250
        )

        if (
            pygame.time.get_ticks()
            - start_time
            > 3000
        ):

            show_start_text = False

    # =========================================
    # 📡 RADAR
    # =========================================

    radar_x = 620
    radar_y = 20

    radar_w = 160
    radar_h = 160

    pygame.draw.rect(
        screen,
        (20, 20, 20),
        (
            radar_x,
            radar_y,
            radar_w,
            radar_h
        ),
        border_radius=8
    )

    pygame.draw.rect(
        screen,
        (0, 255, 0),
        (
            radar_x,
            radar_y,
            radar_w,
            radar_h
        ),
        2,
        border_radius=8
    )

    draw_text(
        'RADAR',
        radar_x + 35,
        radar_y - 2
    )

    # 🔵 player
    px = radar_x + int(
        (
            ship.rect.centerx
            / WIDTH
        ) * radar_w
    )

    py = radar_y + int(
        (
            ship.rect.centery
            / HEIGHT
        ) * radar_h
    )

    pygame.draw.circle(
        screen,
        (0, 150, 255),
        (px, py),
        4
    )

    # 🔴 enemies
    for enemy in enemies:

        ex = radar_x + int(
            (
                enemy.rect.centerx
                / WIDTH
            ) * radar_w
        )

        ey = radar_y + int(
            (
                enemy.rect.centery
                / HEIGHT
            ) * radar_h
        )

        pygame.draw.circle(
            screen,
            (255, 0, 0),
            (ex, ey),
            3
        )

    # 👑 bosses
    for boss in bosses:

        bx = radar_x + int(
            (
                boss.rect.centerx
                / WIDTH
            ) * radar_w
        )

        by = radar_y + int(
            (
                boss.rect.centery
                / HEIGHT
            ) * radar_h
        )

        pygame.draw.circle(
            screen,
            (255, 255, 0),
            (bx, by),
            6
        )

    # =========================================
    # 🏆 GAME FINISHED
    # =========================================
    if stats.level > MAX_LEVEL:

        overlay = pygame.Surface(
            (WIDTH, HEIGHT)
        )

        overlay.set_alpha(180)

        overlay.fill((0, 0, 0))

        screen.blit(
            overlay,
            (0, 0)
        )

        draw_text(
            'ALL MISSIONS COMPLETED',
            150,
            200
        )

        draw_text(
            f'FINAL SCORE : {stats.score}',
            220,
            280
        )

        draw_text(
            'PRESS R TO PLAY AGAIN',
            180,
            360
        )

    # =========================================
    # 💀 GAME OVER SCREEN
    # =========================================
    if (
        not stats.game_active
        and stats.level <= MAX_LEVEL
    ):

        overlay = pygame.Surface(
            (WIDTH, HEIGHT)
        )

        overlay.set_alpha(180)

        overlay.fill((0, 0, 0))

        screen.blit(
            overlay,
            (0, 0)
        )

        draw_text(
            'MISSION FAILED',
            240,
            180
        )

        draw_text(
            f'FINAL SCORE : {stats.score}',
            220,
            260
        )

        draw_text(
            f'LEVEL REACHED : {stats.level}',
            200,
            320
        )

        draw_text(
            'PRESS R TO RESTART',
            200,
            420
        )

        keys = pygame.key.get_pressed()

        if keys[pygame.K_r]:

            stats.reset_stats()

            bullets.empty()

            missiles.empty()

            enemies.empty()

            enemy_bullets.empty()

            explosions.empty()

            health_packs.empty()

            bosses.empty()

            ship = Ship(
                screen,
                stats
            )

            game_started = False

            mission_complete = False

            show_start_text = False

            for _ in range(5):

                spawn_enemy()

    pygame.display.flip()

    clock.tick(60)

pygame.quit()