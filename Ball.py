class Ball:
    def __init__(self, canvas, pixel_size, position):
        self.size = 1
        self.canvas = canvas
        self.pixel_size = pixel_size

        # Initial pos
        self.x, self.y = position[0], position[1]

        # Vel
        self.dx = 1
        self.dy = -1

        # Create block on canvas
        self.display = self.canvas.create_rectangle(
            self.x * pixel_size, self.y * pixel_size,
            (self.x + self.size) * pixel_size, (self.y + 1) * pixel_size,
            fill="white", outline='grey'
        )

    def move(self):
        self.canvas.move(self.display, self.dx * 3, self.dy * 3)

        pos = self.canvas.coords(self.display)

        if pos[0] <= 0 or pos[2] >= 400:
            self.dx *= -1

        if pos[1] <= 0:
            self.dy *= -1