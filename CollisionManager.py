class CollisionManager:
    def __init__(self, canvas, ball, player, blocks, score):
        self.canvas = canvas
        self.ball = ball
        self.player = player
        self.blocks = blocks
        self.score = score

    def check_collisions(self):
        ball_pos = self.canvas.coords(self.ball.display)
        self._check_paddle(ball_pos)
        self._check_blocks(ball_pos)

    def _check_paddle(self, ball_pos):
        player_pos = self.canvas.coords(self.player.sprite)
        if ball_pos[2] >= player_pos[0] and ball_pos[0] <= player_pos[2]:
            if player_pos[1] <= ball_pos[3] <= player_pos[3]:
                paddle_center = (player_pos[0] + player_pos[2]) / 2
                ball_center = (ball_pos[0] + ball_pos[2]) / 2
                offset = (ball_center - paddle_center) / ((player_pos[2] - player_pos[0]) / 2)
                speed = 1.5
                new_dx = offset * 5
                new_dy = -1
                magnitude = (new_dx ** 2 + new_dy ** 2) ** 0.5
                self.ball.dx = (new_dx / magnitude) * speed
                self.ball.dy = (new_dy / magnitude) * speed

    def _check_blocks(self, ball_pos):
        for block in self.blocks[:]:  # Copy list
            block_pos = self.canvas.coords(block.display)
            if (ball_pos[2] >= block_pos[0] and ball_pos[0] <= block_pos[2] and
                    ball_pos[3] >= block_pos[1] and ball_pos[1] <= block_pos[3]):
                overlap_left = ball_pos[2] - block_pos[0]
                overlap_right = block_pos[2] - ball_pos[0]
                overlap_top = ball_pos[3] - block_pos[1]
                overlap_bottom = block_pos[3] - ball_pos[1]
                min_overlap = min(overlap_left, overlap_right, overlap_top, overlap_bottom)

                if min_overlap == overlap_left or min_overlap == overlap_right:
                    self.ball.dx *= -1
                else:
                    self.ball.dy *= -1

                self.canvas.delete(block.display)
                self.blocks.remove(block)
                self.score.add_points(10)
                break