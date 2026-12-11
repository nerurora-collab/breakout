class Score:
    high_score = 0  # Persists across games in the same session

    def __init__(self, canvas):
        self.canvas = canvas
        self.current = 0

        self.score_text = self.canvas.create_text(
            10, 5, anchor="nw", text=f"Score: {self.current}", fill="white", font=("Arial", 10, "bold")
        )
        self.high_score_text = self.canvas.create_text(
            390, 5, anchor="ne", text=f"High Score: {Score.high_score}", fill="yellow", font=("Arial", 10, "bold")
        )

    def add_points(self, points=10):
        self.current += points
        self.canvas.itemconfig(self.score_text, text=f"Score: {self.current}")

        if self.current > Score.high_score:
            Score.high_score = self.current
            self.canvas.itemconfig(self.high_score_text, text=f"High Score: {Score.high_score}")