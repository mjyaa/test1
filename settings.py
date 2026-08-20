class Settings:
    """存储游戏 外星人入侵 中所有设置的类"""
    def __init__(self):
        """初始化游戏设置"""
        # 屏幕设置
        self.screen_width = 900
        self.screen_height = 600
        self.bg_color = (230,230,230)
        self.ship_speed = 1.5
        self.ship_limit = 2
        #子弹设置
        self.bullet_speed = 2.5
        self.bullet_width = 3000
        self.bullet_height = 15
        self.bullet_color = (60,60,60)
        self.bullets_allowed = 30
        # 外星人设置
        self.alien_speed = 2.0
        self.fleet_drop_speed = 30

        # 以什么速度加快游戏节奏
        self.speedup_scale = 2
        # 外星人分数的提高速度
        self.score_scale = 2
        self.initialize_dynamic_settings()
        #fleet_direction 为1表示向右移动，为-1表示向左移动
        self.fleet_direction = 1
    def initialize_dynamic_settings(self):
        """初始化随游戏而变化的设置"""
        self.ship_speed = 1.5
        self.bullet_speed = 2.5
        self.alien_speed = 2.0
        self.fleet_direction = 1

        # 记分设置
        self.alien_points = 50
    
    def increase_speed(self):
        """提高速度设置的值和外星人分数"""
        self.ship_speed *=self.speedup_scale
        self.bullet_speed *=self.speedup_scale
        self.alien_speed *=self.speedup_scale
        self.alien_points = int(self.score_scale * self.alien_points)
        print(self.alien_points)
        


