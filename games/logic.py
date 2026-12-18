import random


class PingEngine:
    def __init__(
        self,
        width=600,
        height=400,
        paddle_h=80,
        speed_x=5,
        speed_y=4,
        vs_bot=True,
        bot_speed=4.2,
    ):
        self.width = width
        self.height = height
        self.paddle_h = paddle_h
        self.speed_x = speed_x
        self.speed_y = speed_y
        self.vs_bot = vs_bot
        self.bot_speed = bot_speed
        self.left_y = height // 2 - paddle_h // 2
        self.right_y = height // 2 - paddle_h // 2
        self.left_score = 0
        self.right_score = 0
        self.reset_ball()

    def reset_ball(self, direction=1):
        self.ball_x = self.width // 2
        self.ball_y = self.height // 2
        self.vx = self.speed_x * direction
        self.vy = random.choice([-self.speed_y, self.speed_y])

    def update_bot(self, min_y=0, max_y=None):
        if not self.vs_bot:
            return
        if max_y is None:
            max_y = self.height - self.paddle_h

        paddle_center = self.right_y + self.paddle_h / 2
        deadzone = max(2, self.paddle_h * 0.15)
        target_y = self.ball_y if self.vx > 0 else self.height / 2

        if paddle_center < target_y - deadzone:
            self.right_y = min(max_y, self.right_y + self.bot_speed)
        elif paddle_center > target_y + deadzone:
            self.right_y = max(min_y, self.right_y - self.bot_speed)

    def step(self, left_x=25, right_x=None, wall_margin=10):
        if right_x is None:
            right_x = self.width - 25

        self.ball_x += self.vx
        self.ball_y += self.vy

        if self.ball_y <= wall_margin or self.ball_y >= self.height - wall_margin:
            self.vy *= -1
            self.ball_y = max(wall_margin, min(self.height - wall_margin, self.ball_y))

        if (
            self.vx < 0
            and self.ball_x <= left_x
            and self.left_y <= self.ball_y <= self.left_y + self.paddle_h
        ):
            self.vx = abs(self.vx)

        if (
            self.vx > 0
            and self.ball_x >= right_x
            and self.right_y <= self.ball_y <= self.right_y + self.paddle_h
        ):
            self.vx = -abs(self.vx)

        if self.ball_x < 0:
            self.right_score += 1
            self.reset_ball(direction=1)
        elif self.ball_x > self.width:
            self.left_score += 1
            self.reset_ball(direction=-1)
