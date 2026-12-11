import tkinter as tk
import random


class Block:
    def __init__(self, canvas, pixel_size, position):
        self.size = 5
        self.canvas = canvas
        colors = ["#FF5733", "#FFC300", "#DAF7A6", "#33FF57", "#3357FF", "#C70039"]
        self.x, self.y = position[0], position[1]
        self.display = self.canvas.create_rectangle(
            self.x * pixel_size, self.y * pixel_size,
            (self.x + self.size) * pixel_size, (self.y + 1) * pixel_size,
            fill=random.choice(colors), outline='black'
        )


class Ball:
    def __init__(self, canvas, pixel_size, position):
        self.size = 1
        self.canvas = canvas
        self.pixel_size = pixel_size
        self.dx = 3
        self.dy = -3
        self.display = self.canvas.create_oval(
            position[0] * pixel_size, position[1] * pixel_size,
            (position[0] + self.size) * pixel_size, (position[1] + self.size) * pixel_size,
            fill="white", outline="gray"
        )

    def move(self):
        self.canvas.move(self.display, self.dx, self.dy)
        pos = self.canvas.coords(self.display)
        # Rebote paredes (Ancho 400)
        if pos[0] <= 0 or pos[2] >= 400:
            self.dx *= -1
        # Rebote techo
        if pos[1] <= 0:
            self.dy *= -1


class Player:
    def __init__(self, canvas, pixel_size):
        self.canvas = canvas
        self.pixel_size = pixel_size
        self.size = 7
        self.x, self.y = 17, 18
        self.sprite = self.canvas.create_rectangle(
            self.x * pixel_size, self.y * pixel_size,
            (self.x + self.size) * pixel_size, (self.y + 1) * pixel_size,
            fill="#00FFCC", outline="white"
        )

    def move(self, direction):
        step = 3
        if direction == "Left" and self.x > 0:
            self.x -= step
        elif direction == "Right" and self.x < (40 - self.size):
            self.x += step

        new_x = self.x * self.pixel_size
        self.canvas.coords(self.sprite, new_x, self.y * self.pixel_size,
                           new_x + self.size * self.pixel_size, (self.y + 1) * self.pixel_size)


class Game:
    def __init__(self, window):
        self.window = window
        self.window.title("Python BreakOut")
        self.pixel_size = 10
        self.canvas = tk.Canvas(window, width=400, height=200, bg="#1a1a1a", highlightthickness=0)
        self.canvas.pack()

        self.player = Player(self.canvas, self.pixel_size)
        self.blocks = []

        # Generar bloques (8 columnas x 4 filas)
        for i in range(8):
            for j in range(4):
                block = Block(self.canvas, self.pixel_size, position=[i * 5, j + 2])
                self.blocks.append(block)

        self.ball = Ball(self.canvas, self.pixel_size, position=[20, 15])
        self.window.bind("<KeyPress>", self.handle_input)
        self.start_game = False
        self.running = True
        self.update()

    def handle_input(self, event):
        if event.keysym in ['Left', 'Right']:
            self.start_game = True
            self.player.move(event.keysym)

    def update(self):
        if not self.running: return

        if self.start_game:
            self.ball.move()
            ball_pos = self.canvas.coords(self.ball.display)

            # Condición: Perder
            if ball_pos[3] >= 200:
                self.end_screen("GAME OVER", "red")
                return

            # Colisión con Player
            p_pos = self.canvas.coords(self.player.sprite)
            if self.check_collision(ball_pos, p_pos):
                self.ball.dy *= -1
                # Reposicionar bola arriba del paddle para evitar bugs
                self.canvas.move(self.ball.display, 0, -5)

            # Colisión con Bloques
            for block in self.blocks[:]:
                if self.check_collision(ball_pos, self.canvas.coords(block.display)):
                    self.ball.dy *= -1
                    self.canvas.delete(block.display)
                    self.blocks.remove(block)
                    break

            # Condición: Ganar
            if not self.blocks:
                self.end_screen("¡VICTORIA!", "yellow")
                return

        self.window.after(20, self.update)

    def check_collision(self, pos1, pos2):
        return pos1[2] >= pos2[0] and pos1[0] <= pos2[2] and \
            pos1[3] >= pos2[1] and pos1[1] <= pos2[3]

    def end_screen(self, msg, color):
        self.running = False
        self.canvas.create_text(200, 100, text=msg, fill=color, font=("Verdana", 24, "bold"))


if __name__ == "__main__":
    root = tk.Tk()
    game = Game(root)
    root.mainloop()