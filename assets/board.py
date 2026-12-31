from assets.pieces import *


class Board:
    def __init__(self):
        self.board = self.create_board()
        self.set_up_pieces()
        self.turn = "white"
        self.selected = None
        self.valid_moves = []
        self.last_move = None
        self.game_state = None
        self.winner = None
        self.promotion = None

    def create_board(self):
        board = [[None for _ in range(8)] for _ in range(8)]
        return board

    def set_up_pieces(self):
        self.board[0] = [
            Rook("black", (0, 0)),
            Knight("black", (0, 1)),
            Bishop("black", (0, 2)),
            Queen("black", (0, 3)),
            King("black", (0, 4)),
            Bishop("black", (0, 5)),
            Knight("black", (0, 6)),
            Rook("black", (0, 7)),
        ]

        for col in range(8):
            self.board[1][col] = Pawn("black", (1, col))

        self.board[7] = [
            Rook("white", (7, 0)),
            Knight("white", (7, 1)),
            Bishop("white", (7, 2)),
            Queen("white", (7, 3)),
            King("white", (7, 4)),
            Bishop("white", (7, 5)),
            Knight("white", (7, 6)),
            Rook("white", (7, 7)),
        ]

        for col in range(8):
            self.board[6][col] = Pawn("white", (6, col))

    def move_piece(self, start, end):

        sr, sc = start
        er, ec = end

        piece = self.board[sr][sc]

        if piece.name == "king" and ec == sc + 2:

            rook = self.board[sr][7]

            self.board[sr][5] = rook
            self.board[sr][7] = None

            rook.position = (sr, 5)
            rook.has_moved = True

        if piece.name == "king" and ec == sc - 3:

            rook = self.board[sr][7]

            self.board[sr][3] = rook
            self.board[sr][0] = None

            rook.position = (sr, 3)
            rook.has_moved = True

        self.board[er][ec] = piece
        self.board[sr][sc] = None

        piece.position = (er, ec)
        piece.has_moved = True

        self.last_move = (start, end)

        self.selected = None
        self.valid_moves = []

        if piece.name == "pawn" and (er == 0 or er == 7):
            self.promotion = (er, ec)
            return

        self.finish_turn()

    def finish_turn(self):
        self.turn = "black" if self.turn == "white" else "white"

        result = self.game_over()

        if result == "checkmate":
            self.game_state = "checkmate"
            self.winner = "black" if self.turn == "white" else "white"

        elif result == "stalemate":
            self.game_state = "stalemate"

    def promote(self, name):
        r, c = self.promotion
        color = self.board[r][c].color
        classes = {"queen": Queen, "rook": Rook, "bishop": Bishop, "knight": Knight}

        new_piece = classes[name](color, (r, c))
        new_piece.has_moved = True
        self.board[r][c] = new_piece

        self.promotion = None

        self.finish_turn()


    def select(self, pos):
        r, c = pos
        piece = self.board[r][c]
        if piece and piece.color == self.turn:
            self.selected = pos
            self.valid_moves = self.get_legal_moves(piece)
        else:
            self.selected = None
            self.valid_moves = []

    def try_move(self, pos):
        if self.selected and pos in self.valid_moves:
            self.move_piece(self.selected, pos)
            return True
        return False

    def find_king(self, color):
        for r in range(8):
            for c in range(8):
                piece = self.board[r][c]
                if piece and piece.name == "king" and piece.color == color:
                    return (r, c)
        return None

    def is_attacked(self, pos, by_color):
        for r in range(8):
            for c in range(8):
                piece = self.board[r][c]
                if piece and piece.color == by_color:
                    if pos in piece.get_valid_moves(self):
                        return True
        return False

    def is_in_check(self, color):
        king_pos = self.find_king(color)
        if king_pos is None:
            return False
        enemy = "black" if color == "white" else "white"
        return self.is_attacked(king_pos, enemy)

    def get_legal_moves(self, piece):
        legal = []
        start = piece.position
        sr, sc = start

        for move in piece.get_valid_moves(self):
            er, ec = move
            captured = self.board[er][ec]

            self.board[er][ec] = piece
            self.board[sr][sc] = None
            piece.position = move

            if not self.is_in_check(piece.color):
                legal.append(move)

            self.board[sr][sc] = piece
            self.board[er][ec] = captured
            piece.position = start

            if piece.name == "king":
                if self.can_castle_king_side(piece.color):
                    legal.append((start[0], 6))

            if piece.name == "king":
                if self.can_castle_queen_side(piece.color):
                    legal.append((start[0], 1))

        return legal

    def has_any_legal_moves(self, color):
        for r in range(8):
            for c in range(8):
                piece = self.board[r][c]
                if piece and piece.color == color:
                    if self.get_legal_moves(piece):
                        return True
        return False

    def game_over(self):
        if not self.has_any_legal_moves(self.turn):
            if self.is_in_check(self.turn):
                return "checkmate"
            return "stalemate"
        else:
            return "black" if self.turn == "white" else "white"

    def can_castle_king_side(self, color):
        row = 7 if color == "white" else 0

        king = self.board[row][4]
        rook = self.board[row][0]

        enemy = "black" if color == "white" else "white"

        if king is None or rook is None:
            return False

        if king.name != "king" or rook.name != "rook":
            return False

        if king.has_moved or rook.has_moved:
            return False

        if self.board[row][5] is not None:
            return False

        if self.board[row][6] is not None:
            return False

        if self.is_attacked((row, 4), enemy):
            return False

        if self.is_attacked((row, 5), enemy):
            return False

        if self.is_attacked((row, 6), enemy):
            return False

        return True

    def can_castle_queen_side(self, color):
        row = 7 if color == "white" else 0

        king = self.board[row][4]
        rook = self.board[row][7]

        enemy = "black" if color == "white" else "white"

        if king is None or rook is None:
            return False

        if king.name != "king" or rook.name != "rook":
            return False

        if king.has_moved or rook.has_moved:
            return False

        if self.board[row][1] is not None:
            return False

        if self.board[row][2] is not None:
            return False

        if self.board[row][3] is not None:
            return False

        if self.is_attacked((row, 4), enemy):
            return False

        if self.is_attacked((row, 3), enemy):
            return False

        if self.is_attacked((row, 2), enemy):
            return False

        if self.is_attacked((row, 1), enemy):
            return False

        return True


