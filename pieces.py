class Piece:
    def __init__(self, color: str, position: tuple):
        self.color = color.lower()
        self.position = position
        self.has_moved = False

    def get_valid_moves(self, board): ...


class Pawn(Piece):
    def __init__(self, color, position):
        Piece.__init__(self, color, position)
        self.name = "pawn"

    def get_valid_moves(self, board) -> list:

        moves = []

        row, col = self.position
        direction = -1 if self.color == "white" else 1
        start_row = 6 if self.color == "white" else 1
        new_row = row + direction

        if 0 <= new_row < 8:
            if board.board[new_row][col] is None:
                moves.append((new_row, col))

                if row == start_row:
                    two_row = row + direction * 2

                    if board.board[two_row][col] is None:
                        moves.append((two_row, col))

        for i in [-1, 1]:
            new_col = col + i
            new_row = row + direction

            if 0 <= new_row < 8 and 0 <= new_col < 8:
                target = board.board[new_row][new_col]

                if target != None and target.color != self.color:
                    moves.append((new_row, new_col))
        return moves


class Rook(Piece):
    def __init__(self, color, position):
        Piece.__init__(self, color, position)
        self.name = "rook"

    def get_valid_moves(self, board):

        moves = []

        row, col = self.position

        direction = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        for i, j in direction:
            new_row = row + i
            new_col = col + j

            while 0 <= new_row < 8 and 0 <= new_col < 8:
                target = board.board[new_row][new_col]

                if target is None:
                    moves.append((new_row, new_col))

                elif target.color != self.color:
                    moves.append((new_row, new_col))
                    break

                else:
                    break

                new_row += i
                new_col += j

        return moves


class Bishop(Piece):
    def __init__(self, color, position):
        Piece.__init__(self, color, position)
        self.name = "bishop"

    def get_valid_moves(self, board):

        moves = []
        row, col = self.position

        direction = [(1, 1), (1, -1), (-1, 1), (-1, -1)]

        for i, j in direction:
            new_row = row + i
            new_col = col + j

            while 0 <= new_row < 8 and 0 <= new_col < 8:
                target = board.board[new_row][new_col]

                if target is None:
                    moves.append((new_row, new_col))

                elif target.color != self.color:
                    moves.append((new_row, new_col))
                    break

                else:
                    break

                new_row += i
                new_col += j

        return moves


class Queen(Piece):
    def __init__(self, color, position):
        Piece.__init__(self, color, position)
        self.name = "queen"

    def get_valid_moves(self, board):

        moves = []
        row, col = self.position

        direction = [
            (0, 1),
            (0, -1),
            (1, 0),
            (-1, 0),
            (1, 1),
            (1, -1),
            (-1, 1),
            (-1, -1),
        ]

        for i, j in direction:
            new_row = row + i
            new_col = col + j

            while 0 <= new_row < 8 and 0 <= new_col < 8:
                target = board.board[new_row][new_col]

                if target is None:
                    moves.append((new_row, new_col))

                elif target.color != self.color:
                    moves.append((new_row, new_col))
                    break

                else:
                    break

                new_row += i
                new_col += j

        return moves


class Knight(Piece):
    def __init__(self, color, position):
        Piece.__init__(self, color, position)
        self.name = "knight"

    def get_valid_moves(self, board):

        moves = []
        row, col = self.position

        direction = [
            (-2, -1),
            (-2, 1),
            (2, -1),
            (2, 1),
            (-1, -2),
            (-1, 2),
            (1, -2),
            (1, 2),
        ]

        for i, j in direction:
            new_row = row + i
            new_col = col + j

            if 0 <= new_row < 8 and 0 <= new_col < 8:
                target = board.board[new_row][new_col]

                if target is None or target.color != self.color:
                    moves.append((new_row, new_col))

        return moves


class King(Piece):
    def __init__(self, color, position):
        Piece.__init__(self, color, position)
        self.name = "king"

    def get_valid_moves(self, board):

        moves = []
        row, col = self.position

        direction = [
            (-1, -1), (-1, 0), (-1, 1),
            (0, -1),           (0, 1),
            (1, -1), (1, 0),   (1, 1)
        ]

        for i, j in direction:
            new_row = row + i
            new_col = col + j

            if 0 <= new_row < 8 and 0 <= new_col < 8:
                target = board.board[new_row][new_col]

                if target is None or target.color != self.color:
                    moves.append((new_row, new_col))

        return moves
