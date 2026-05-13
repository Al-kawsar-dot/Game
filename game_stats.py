class GameStats:

    def __init__(self):

        self.max_health = 5

        self.health = self.max_health

        self.score = 0

        self.game_active = True

        # 🆕 LEVEL SYSTEM
        self.level = 1

        self.enemies_destroyed = 0

        self.boss_spawned = False

    def reset_stats(self):

        self.health = self.max_health

        self.score = 0

        self.game_active = True

        self.level = 1

        self.enemies_destroyed = 0

        self.boss_spawned = False