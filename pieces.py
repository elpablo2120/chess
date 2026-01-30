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

class Bishop(Piece):
    def __init__(self, color, row, column):
        super().__init__(color, row, column)
        self.name = "B"

class Knight(Piece):
    def __init__(self, color, row, column):
        super().__init__(color, row, column)
        self.name = "Kn"

class Rook(Piece):
    def __init__(self, color, row, column):
        super().__init__(color, row, column)
        self.name = "R"

class Pawn(Piece):
    def __init__(self, color, row, column):
        super().__init__(color, row, column)
        self.name = "P"