import random

colors = ["red", "orange", "yellow", "green", "blue", "purple", "pink"]

class Block:
    def __init__(self, canvas, pixel_size, position):
        self.size = 5
        self.canvas = canvas
        self.pixel_size = pixel_size

        # Initial pos
        self.x, self.y = position[0], position[1]

        # Create block on canvas
        self.display = self.canvas.create_rectangle(
            self.x * pixel_size, self.y * pixel_size,
            (self.x + self.size) * pixel_size, (self.y + 1) * pixel_size,
            fill=random.choice(colors), outline='grey'
        )