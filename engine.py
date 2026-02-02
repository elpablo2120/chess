from pieces import *

class Board:
    def __init__(self):
        self.board = [[None for _ in range(8)] for _ in range(8)]
        self.setup_pieces()

    def setup_pieces(self):
        back_rank = [Rook, Knight, Bishop, Queen, King, Bishop, Knight, Rook]

        # Black pieces
        for col, piece_class in enumerate(back_rank):
            self.board[0][col] = piece_class("black", 0, col)
        for col in range(8):
            self.board[1][col] = Pawn("black", 1, col)

        # White pieces
        for col, piece_class in enumerate(back_rank):
            self.board[7][col] = piece_class("white", 7, col)
        for col in range(8):
            self.board[6][col] = Pawn("white", 6, col)

    def print_board(self):
        for row in self.board:
            print(row)

    def get_piece(self, row, col):
        return self.board[row][col]

    def move(self, piece, to_row, to_col):
        from_row, from_col = piece.row, piece.column

        self.board[to_row][to_col] = piece
        self.board[from_row][from_col] = None

        piece.row = to_row
        piece.column = to_col
