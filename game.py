import tkinter as tk
from Player import Player
from Blocks import Block
from Ball import Ball
from Score import Score
from CollisionManager import CollisionManager


class Game:
    def __init__(self, window):
        self.window = window
        self.window.title("BreakOut Game")

        # Grid settings
        self.pixel_size = 10
        self.canvas = tk.Canvas(window, width=400, height=200, bg="black")
        self.canvas.pack()

        # Score setup
        self.score = Score(self.canvas)

        # Player starting position (in grid units)
        self.player = Player(self.canvas, pixel_size=self.pixel_size)
        self.blocks = []

        # Spawn blocks
        for i in range(8):
            for j in range(6):
                block = Block(self.canvas, pixel_size=self.pixel_size, position=[i * 5, j + 2])
                self.blocks.append(block)

        # Spawn ball
        self.ball = Ball(self.canvas, pixel_size=self.pixel_size, position=[22, 18])

        # Collision manager
        self.collisions = CollisionManager(self.canvas, self.ball, self.player, self.blocks, self.score)

        # Controls
        self.window.bind("<KeyPress>", self.move_player)
        self.start_game = False
        self.running = True
        self.update()

    def move_player(self, event):
        if not self.running and event.keysym.lower() == 'r':  # Press 'R' to restart
            self.canvas.destroy()
            Game(self.window)
            return

        self.start_game = True
        if self.running and event.keysym == 'Left' and self.player.x > 1:
            self.player.move("Left")
        elif self.running and event.keysym == 'Right' and self.player.x < 40 - self.player.size:
            self.player.move("Right")

    def update(self):
        if not self.running:
            return

        if self.start_game:
            self.ball.move()
            ball_pos = self.canvas.coords(self.ball.display)

            if not self.blocks:
                self.win()
                return

            if ball_pos[3] >= 210:
                self.game_over()
                return

            self.collisions.check_collisions()

        self.window.after(20, self.update)

    def game_over(self):
        self.running = False
        self.canvas.create_text(
            200, 100, text="GAME OVER\nPress R to Restart", fill="red", font=("Arial", 20, "bold"), justify="center"
        )

    def win(self):
        self.running = False
        self.canvas.create_text(
            200, 100, text="YOU WON\nPress R to Restart", fill="white", font=("Arial", 20, "bold"), justify="center"
        )


window = tk.Tk()
game = Game(window)
window.mainloop()