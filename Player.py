class Player:
    def __init__(self, canvas, pixel_size):
        self.canvas = canvas
        self.pixel_size = pixel_size
        self.size = 5

        # Initial pos
        self.x, self.y = 20, 19

        # Create player on canvas
        self.sprite = self.canvas.create_rectangle(
            self.x * pixel_size, self.y * pixel_size,
            (self.x + self.size) * pixel_size, (self.y + 1) * pixel_size,
            fill="green", outline="grey"
        )

    def move(self, direction):
        if direction == "Left":
            self.x -= 1
        elif direction == "Right":
            self.x += 1

        # Update position in canvas
        new_x = self.x * self.pixel_size
        new_y = self.y * self.pixel_size
        self.canvas.coords(self.sprite, new_x, new_y,
                           new_x + self.size * self.pixel_size, new_y + self.pixel_size)