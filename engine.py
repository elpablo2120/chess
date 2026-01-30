from pieces import *

class Board:
    def __init__(self):
        self.board = [[None for _ in range(8)] for _ in range(8)]
        self.setup_pieces()

    def setup_pieces(self):
        # Black king
        black_king = King("black", 0, 4)
        self.board[0][4] = black_king

        # Black Queen
        black_queen = Queen("black", 0, 3)
        self.board[0][3] = black_queen

        # White king
        white_king = King("white", 7, 4)
        self.board[7][4] = white_king

        # White Queen
        white_queen = Queen("white", 0, 3)
        self.board[7][3] = white_queen

    def print_board(self):
        for row in self.board:
            print(row)
