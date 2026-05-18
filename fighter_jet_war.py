import pygame
import random
import os
import time

from ship import Ship
from enemy import Enemy
from bullet import Bullet
from missile import Missile
from enemy_bullet import EnemyBullet
from explostion import Explosion
from game_stats import GameStats
from health_pack import HealthPack
from boss_enemy import BossEnemy
from plasma_ball import PlasmaBall
from powerup import PowerUp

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

# 🔊 SOUNDS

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
boss_warning_sound = pygame.mixer.Sound(
    'boss_warning.mp3'
)
missile_sound = pygame.mixer.Sound(
    'missile_sound.mp3'
)
# 🌌 LEVEL BACKGROUNDS 
backgrounds = {

    1: pygame.transform.scale(
        pygame.image.load(
            os.path.join("sky.png")
        ).convert(),
        (WIDTH, HEIGHT)
    ),

    2: pygame.transform.scale(
        pygame.image.load(
            os.path.join("space.png")
        ).convert(),
        (WIDTH, HEIGHT)
    ),

    3: pygame.transform.scale(
        pygame.image.load(
            os.path.join("moon.png")
        ).convert(),
        (WIDTH, HEIGHT)
    ),

    4: pygame.transform.scale(
        pygame.image.load(
            os.path.join("space2.png")
        ).convert(),
        (WIDTH, HEIGHT)
    ),

    5: pygame.transform.scale(
        pygame.image.load(
            os.path.join("moon2.png")
        ).convert(),
        (WIDTH, HEIGHT)
    )
}

# 🎮 GAME OBJECTS
stats = GameStats()
ship = Ship(screen, stats)
bullets = pygame.sprite.Group()
missiles = pygame.sprite.Group()
enemies = pygame.sprite.Group()
enemy_bullets = pygame.sprite.Group()
plasma_balls = pygame.sprite.Group()
explosions = pygame.sprite.Group()
health_packs = pygame.sprite.Group()
bosses = pygame.sprite.Group()
powerups = pygame.sprite.Group()

# 🎮 START + MISSION SYSTEM
show_start_text = True
game_started = False

# ⏳ intro delay
enemy_start_delay = 4000
start_time = 0
mission_complete = False
# 🚨 boss warning system
boss_warning = False
boss_warning_time = 0
mission_timer = 0

MAX_LEVEL = 5    
MAX_LIVES=2
lives=MAX_LIVES
# 🔫 BULLET POWER
bullet_power = 1
bullet_power_time = 0
BULLET_POWER_DURATION = 8000

# ✈️ SHIP CLONE POWER
clone_power = 1
clone_power_time = 0
CLONE_POWER_DURATION = 8000
# ⏸️ respawn pause
respawn_pause = False
respawn_time = 0
RESPAWN_DELAY = 3000

# 🚀 MISSILE RELOAD SYSTEM
missile_count = 3
missile_reload = False
missile_reload_time = 0
MISSILE_RELOAD_DELAY = 5000

# 👾 SPAWN ENEMY
def spawn_enemy():
    enemies.add(
        Enemy(screen)
    )

# 📝 DRAW TEXT
def draw_text(text, x, y):
    img = font.render(
        text,
        True,
        (255, 255, 255)
    )

    screen.blit(img, (x, y))

# 🔄 MAIN LOOP
running = True
while running:
    # 🌤 background
    # 🌌 current level background
    current_bg = backgrounds.get(stats.level, backgrounds[5])
    screen.blit(current_bg, (0, 0))
    # 🎮 EVENTS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        # ▶ START GAME
        if event.type == pygame.KEYDOWN:
           if (event.key == pygame.K_s and not game_started and show_start_text ):
              # 🔊 play intro voice
              game_on_sound.play()
              start_time = pygame.time.get_ticks()

              # ⏳ intro running
              show_start_text = False
        # 🎯 GAMEPLAY CONTROLS
        if (
            event.type == pygame.KEYDOWN
            and stats.game_active
            and game_started
            and not mission_complete
        ):
            # 🔫 bullet
            if event.key == pygame.K_SPACE:
                shoot_sound.play()
                # 🔫 normal bullet
                bullets.add( Bullet(screen, ship))
                # 🔫 double bullet
                if bullet_power >= 2:
                   left_bullet = Bullet(screen, ship)
                   left_bullet.rect.x -= 20
                   bullets.add(left_bullet)\
                   
                # ✈️ clone bullets
                if clone_power >= 2:
                   clone_left = Bullet(screen, ship)
                   clone_left.rect.x -= 80
                   bullets.add(clone_left)

                if clone_power >= 3:
                   clone_right = Bullet(screen, ship)
                   clone_right.rect.x += 80
                   bullets.add(clone_right)
                # 🔫 triple bullet
                if bullet_power >= 3:
                   right_bullet = Bullet(screen, ship)
                   right_bullet.rect.x += 20
                   bullets.add(right_bullet)

            # 🚀 missile
            if event.key == pygame.K_m:
               # 🚀 missile available
               if (missile_count > 0 and not missile_reload ):
                  missile_sound.play()
                  missiles.add(Missile(screen, ship))
                  missile_count -= 1

                  # ⏳ start reload
                  if missile_count <= 0:
                     missile_reload = True
                     missile_reload_time = pygame.time.get_ticks()
    
    # 🚀 MISSION COMPLETE
    if mission_complete:
        current_bg = backgrounds.get( stats.level, backgrounds[5])
        screen.blit(current_bg, (0, 0))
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
    # ⏸️ RESPAWN TIMER
    if respawn_pause:
        draw_text('RESPAWNING...',280,260)

        if (pygame.time.get_ticks() - respawn_time > RESPAWN_DELAY ):
           respawn_pause = False
           # 🛡 temporary shield
           ship.invincible = True
           ship.invincible_time = time.time()
    # 🎯 GAME LOGIC
    if (stats.game_active and game_started and not respawn_pause):
        keys = pygame.key.get_pressed()
        ship.update(keys)
        bullets.update()
        missiles.update()
        enemy_bullets.update()
        plasma_balls.update()
        explosions.update()
        health_packs.update()
        powerups.update()
        # 🚀 MISSILE RELOAD TIMER
        if missile_reload:
           current_time = pygame.time.get_ticks()
           if (current_time - missile_reload_time >= MISSILE_RELOAD_DELAY ):
              missile_count = 3
              missile_reload = False

        # 🔫 bullet power timeout
        current_time = pygame.time.get_ticks()
        if ( bullet_power > 1 and current_time - bullet_power_time > BULLET_POWER_DURATION):
           bullet_power = 1

        # ✈️ clone timeout
        if (clone_power > 1 and current_time - clone_power_time > CLONE_POWER_DURATION):
           clone_power = 1

        # 👑 bosses
        for boss in bosses:
            boss.update(ship)
        # 🚨 BOSS WARNING TIMER
        if boss_warning:
           # 📢 warning text
           draw_text('WARNING : BOSS IS COMING',180,250 )

           # ⏳ after warning
           if (pygame.time.get_ticks() - boss_warning_time> 4000):
              boss = BossEnemy( screen,stats.level)

              # 👑 start from outside screen
              boss.rect.center = (400, -120)
              bosses.add(boss)
              stats.boss_spawned = True
              boss_warning = False

        # 👾 ENEMY UPDATE
        # ⏳ wait before enemies move
        allow_enemy_move = (pygame.time.get_ticks() - start_time > enemy_start_delay)
        for enemy in enemies:
            if allow_enemy_move:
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
                # ⚡ plasma attack
               if random.randint(1, 1000) < 3:
                  plasma_balls.add(PlasmaBall( screen, enemy )
    )

        # 💥 BULLET HIT ENEMY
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

                    explosions.add( Explosion( enemy.rect.center))

                    # ❤️ health drop
                    if random.randint(1, 100) <= 25:
                       health_packs.add( HealthPack(screen, enemy.rect.center ) )

                    # 🎁 random power drop
                    drop_chance = random.randint(1, 100)

                    # 🔫 bullet upgrade
                    if drop_chance <= 10:
                       powerups.add(
                       PowerUp( screen, enemy.rect.center,"bullet") )

                    # ✈️ clone upgrade
                    elif drop_chance <= 15:
                        powerups.add(
                        PowerUp(screen, enemy.rect.center,"clone"))

                    # 👾 respawn
                    if not stats.boss_spawned:
                       spawn_enemy()

        # 🚀 MISSILE HIT ENEMY
        missile_hits = pygame.sprite.groupcollide(
            missiles,
            enemies,
            True,
            False
        )

        for missile, hit_enemies in missile_hits.items():
            enemy = hit_enemies[0]
            dead = enemy.take_damage(3)

            if dead:
                enemy.kill()
                stats.score += 3
                stats.enemies_destroyed += 1
                explosion_sound.play()
                explosions.add( Explosion(enemy.rect.center))

                # ❤️ health drop
                if random.randint(1, 100) <= 25:
                   health_packs.add( HealthPack(screen, enemy.rect.center) )

                # 🎁 power drop
                drop_chance = random.randint(1, 100)
                if drop_chance <= 10:
                   powerups.add( PowerUp(screen,  enemy.rect.center, "bullet"))

                elif drop_chance <= 15:
                    powerups.add( PowerUp(screen, enemy.rect.center, "clone"))

                # 👾 respawn
                if not stats.boss_spawned:
                   spawn_enemy()

        # 👑 BOSS SPAWN
        if (stats.enemies_destroyed >= 10 and not stats.boss_spawned and not boss_warning ):
            # 🚨 start warning
            boss_warning = True
            boss_warning_time = pygame.time.get_ticks()
            boss_warning_sound.play()

        # 💥 BULLET HIT BOSS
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

        # 🚀 MISSILE HIT BOSS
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
                boss.take_damage(3)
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

        # 💀 ENEMY BULLET HIT PLAYER
        hit = pygame.sprite.spritecollide(
            ship,
            enemy_bullets,
            True
        )
        if hit:
            damage_sound.play()
            ship.take_damage()
        
        # ⚡ plasma hit
        plasma_hit = pygame.sprite.spritecollide(ship, plasma_balls,True)
        if plasma_hit:
           # ⚡ extra damage
           ship.take_damage()
           ship.take_damage()
        # 🔫 BOSS BULLET HIT PLAYER
        for boss in bosses:
            boss_bullet_hit = pygame.sprite.spritecollide(
                ship,
                boss.bullet_group,
                True
            )
            if boss_bullet_hit:
                damage_sound.play()
                ship.take_damage()

        # 🔥 BOSS FIRE HIT PLAYER
        for boss in bosses:
            boss_fire_hit = pygame.sprite.spritecollide(
                ship,
                boss.fire_group,
                True
            )
            if boss_fire_hit:
                damage_sound.play()
                ship.take_damage()
        # ⚡ boss plasma hit
        for boss in bosses:
            plasma_hit = pygame.sprite.spritecollide(ship, boss.plasma_group,True)
            if plasma_hit:
               # ⚡ heavy damage
               ship.take_damage()
               ship.take_damage()
          
        # 💥 ENEMY COLLIDE PLAYER
        hit_player = pygame.sprite.spritecollide(
            ship,
            enemies,
            True
        )
        if hit_player:
            damage_sound.play()
            ship.take_damage()
            spawn_enemy()
        # ❤️ HEALTH PICKUP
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
        # 🎁 POWERUP PICKUP
        picked_power = pygame.sprite.spritecollide(ship,powerups, True)
        for power in picked_power:

            # 🔫 bullet power
            if power.kind == "bullet":
               bullet_power = min(bullet_power + 1, 3 )
               bullet_power_time = pygame.time.get_ticks()

            # ✈️ clone power
            elif power.kind == "clone":
                clone_power = min(clone_power + 1,3)
                clone_power_time = pygame.time.get_ticks()

        # 💀 GAME OVER
        if stats.health <= 0:
           # ❤️ lose life
           lives -= 1
           # 💀 game over
           if lives <= 0:
              stats.game_active = False
           else:
               # ⏸️ start respawn pause
               respawn_pause = True
               respawn_time = pygame.time.get_ticks()
               # ❤️ reset health
               stats.health = stats.max_health
               # ✈ move ship center
               ship.rect.center = (400, 500)

    # 🎨 DRAW OBJECTS
    ship.draw()
    # ✈️ clone ships
    if clone_power >= 2:
       screen.blit(ship.image,(ship.rect.x - 80, ship.rect.y))

    if clone_power >= 3:
       screen.blit( ship.image,( ship.rect.x + 80, ship.rect.y))
        
    bullets.draw(screen)
    plasma_balls.draw(screen)
    missiles.draw(screen)
    enemies.draw(screen)
    # ❤️ enemy health bars
    for enemy in enemies:
        enemy.draw_health_bar()

    enemy_bullets.draw(screen)
    explosions.draw(screen)
    health_packs.draw(screen)
    powerups.draw(screen)

    # 👑 bosses
    for boss in bosses:
        boss.draw()

    # 📊 UI
    draw_text(
        f'Score: {stats.score}',
        10,
        10
    )

    draw_text(
        f'Health: {stats.health}',
        10,
        50
    )

    draw_text(
        f'Lives: {lives}',
        10,
        90
    )

    draw_text(
        f'Level: {stats.level}',
        10,
        130
    )

    draw_text(
        f'Enemies: {stats.enemies_destroyed}/100',
        10,
        170
    )
    # 🚀 missile info
    if missile_reload:
       reload_left = max(0,(MISSILE_RELOAD_DELAY - (pygame.time.get_ticks()- missile_reload_time )) // 1000 )
       draw_text( 
           f'Missiles Reloading: {reload_left}s',
           10,
           210
           )

    else:
        draw_text(
            f'Missiles: {missile_count}/3',
              10,
              210
              )

    # 🎮 START SCREEN
    if show_start_text:
        draw_text( 'PRESS S TO START THE MATCH', 150, 260)

        # 🔊 INTRO VOICE PLAYING
    elif not game_started:
        draw_text( 'GAME IS ON', 300, 260)

        # ⏳ wait until intro ends
        if ( pygame.time.get_ticks() - start_time > 3500):

            # ✅ gameplay starts now
            game_started = True

            # 👾 NOW SPAWN ENEMIES
            for _ in range(5):
                spawn_enemy()

    # 📡 RADAR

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

    # 🏆 GAME FINISHED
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

    # 💀 GAME OVER SCREEN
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
            # ❤️ reset lives
            lives = MAX_LIVES
            bullets.empty()
            missiles.empty()
            enemies.empty()
            enemy_bullets.empty()
            explosions.empty()
            health_packs.empty()
            bosses.empty()
            powerups.empty()
            ship = Ship(
                screen,
                stats
            )
            game_started = False
            mission_complete = False
            show_start_text = True

    pygame.display.flip()
    clock.tick(60)

pygame.quit()