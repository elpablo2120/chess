class Piece:
    def __init__(self, color, row, column):
        self.color = color      # "white" or "black"
        self.row = row
        self.column = column

    def __repr__(self):
        return ("w" if self.color == "white" else "b") + self.name

class King(Piece):
    def __init__(self, color, row, column):
        super().__init__(color, row, column)
        self.name = "K"

class Queen(Piece):
    def __init__(self, color, row, column):
        super().__init__(color, row, column)
        self.name = "Q"

class
