from pprint import pprint
import pygame
from sys import exit
from assets.board import Board

pygame.init()

SQUARE = 80
BOARD_PX = SQUARE * 8
SIDEBAR = 200
EDGE = 20
WIDTH, HEIGHT = BOARD_PX + SIDEBAR, BOARD_PX + EDGE
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Chess")
icon = pygame.image.load("assets/images/black_king.png").convert_alpha()
pygame.display.set_icon(icon)
clock = pygame.time.Clock()
font = pygame.font.SysFont("arial", 22)

LIGHT = (222, 184, 135)
DARK = (101, 67, 33)
SEL = (130, 200, 130, 160)
HINT = (100, 160, 220, 120)
LAST = (220, 220, 100, 120)
SIDE = (30, 30, 30)

PIECE_IMG = {}
for color in ("white", "black"):
    prefix = "white_" if color == "white" else "black_"
    for name in ("pawn", "rook", "knight", "bishop", "queen", "king"):
        path = f"assets/images/{prefix}{name}.png"
        img = pygame.image.load(path).convert_alpha()
        PIECE_IMG[(color, name)] = pygame.transform.smoothscale(img, (SQUARE, SQUARE))

PIECE_SIDE = {}
for key, img in PIECE_IMG.items():
    side = img.copy()
    side.fill((80, 80, 80, 255), special_flags=pygame.BLEND_RGBA_MULT)
    PIECE_SIDE[key] = side

board = Board()

CHOICES = ["queen", "rook", "bishop", "knight"]
CHOICE_RECTS = [pygame.Rect(BOARD_PX + 60, 70 + i * 90, SQUARE, SQUARE) for i in range(4)]

def draw_board():
    screen.fill(SIDE)

    for r in range(8):
        for c in range(8):
            color = LIGHT if (r + c) % 2 == 0 else DARK
            x, y = c * SQUARE, r * SQUARE
            pygame.draw.rect(screen, color, (x, y, SQUARE, SQUARE))

            shine = [min(i + 35, 255) for i in color]
            shade = [max(i - 35, 0) for i in color]
            end = SQUARE - 2
            pygame.draw.line(screen, shine, (x, y), (x + end, y), 3)
            pygame.draw.line(screen, shine, (x, y), (x, y + end), 3)
            pygame.draw.line(screen, shade, (x, y + end), (x + end, y + end), 3)
            pygame.draw.line(screen, shade, (x + end, y), (x + end, y + end), 3)

    pygame.draw.rect(screen, (60, 38, 18), (0, BOARD_PX, BOARD_PX, EDGE))


def draw_highlights(surface):
    overlay = pygame.Surface((SQUARE, SQUARE), pygame.SRCALPHA)
    if board.last_move:
        for r, c in board.last_move:
            overlay.fill(LAST)
            surface.blit(overlay, (c * SQUARE, r * SQUARE))

    if board.selected:
        r, c = board.selected
        overlay.fill(SEL)
        surface.blit(overlay, (c * SQUARE, r * SQUARE))

    for r, c in board.valid_moves:
        overlay.fill(HINT)
        surface.blit(overlay, (c * SQUARE, r * SQUARE))

def make_shadow(w, h, alpha):
    s = pygame.Surface((w, h), pygame.SRCALPHA)
    pygame.draw.ellipse(s, (0, 0, 0, alpha), (0, 0, w, h))
    return s

SHADOW_W, SHADOW_H = int(SQUARE * 0.75), int(SQUARE * 0.2)
SHADOW_NORMAL = make_shadow(SHADOW_W, SHADOW_H, 100)
SHADOW_LIFTED = make_shadow(int(SHADOW_W * 1.15), int(SHADOW_H * 1.15), 80)

def draw_shadow(x, y, lifted):
    s = SHADOW_LIFTED if lifted else SHADOW_NORMAL
    sx = x + (SQUARE - s.get_width()) // 4
    sy = y + SQUARE - s.get_height() - 8
    screen.blit(s, (sx, sy))


def draw_pieces():
    for r in range(8):
        for c in range(8):
            piece = board.board[r][c]
            if not piece:
                continue

            lifted = board.selected == (r, c)
            draw_shadow(c * SQUARE, r * SQUARE, lifted)

            x = c * SQUARE
            y = r * SQUARE - (14 if lifted else 6)

            key = (piece.color, piece.name)

            for depth in range(5, 0, -1):
                screen.blit(PIECE_SIDE[key], (x + depth, y + depth))
            screen.blit(PIECE_IMG[key], (x, y))


def draw_sidebar():
    x = BOARD_PX + 20
    y = 20

    def write(text, color=(255, 255, 255)):
        nonlocal y
        txt = font.render(text, True, color)
        screen.blit(txt, (x, y))
        y += 30

    if board.promotion:
        write("promote")
        for name, rect in zip(CHOICES, CHOICE_RECTS):
            screen.blit(PIECE_IMG[board.turn, name], rect)
    elif board.game_state == "checkmate":
        write("CHECKMATE!", (255, 80, 80))
        write(f"{board.winner} wins!")
    elif board.game_state == "stalemate":
        write("STALEMATE", (200, 200, 80))
        write("Draw")
    elif board.is_in_check(board.turn):
        write("CHECK!", (255, 160, 80))


while 1:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if board.game_state:
                continue

            mx, my = event.pos

            if board.promotion:
                for name, rect in zip(CHOICES, CHOICE_RECTS):
                    if rect.collidepoint(event.pos):
                        board.promote(name)
                        break
                continue

            if mx < BOARD_PX and my < BOARD_PX:
                col, row = mx // SQUARE, my // SQUARE

                if not board.try_move((row, col)):
                    board.select((row, col))

    draw_board()
    draw_highlights(screen)
    draw_pieces()
    draw_sidebar()
    pygame.display.update()
    clock.tick(60)