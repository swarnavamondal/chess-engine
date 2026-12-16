# this is the driver file handling input and current game state object
import pygame as p
from engine import GameState

WIDTH = HEIGHT = 512
DIMENSION = 8  
SQ_SIZE = HEIGHT // DIMENSION   
MAX_FPS = 15
IMAGES = {}

""" Initialize a global dictionary of images. This will be called exactly once in the main."""
def loadImages():
    pieces = ["wP", "wR", "wN", "wB", "wQ", "wK", "bP", "bR", "bN", "bB", "bQ", "bK"]
    for piece in pieces:
        IMAGES[piece] = p.transform.scale(p.image.load("images/" + piece + ".png"), (SQ_SIZE, SQ_SIZE))
    # to access an image use 'IMAGES['wP']' for white pawn, 'IMAGES['bK']' for black king etc.

''' Main driver for the code. This will handle user input and updating the graphics.'''
def main():
    p.init()
    screen = p.display.set_mode((WIDTH, HEIGHT))
    clock = p.time.Clock()
    screen.fill(p.Color("white"))
    gs  = GameState()
    loadImages() #only once before while loop
    running = True
    while running:
        for e in p.event.get():
            if e.type == p.QUIT:
                running = False
        DrawGameState(screen, gs)
        clock.tick(MAX_FPS)
        p.display.flip()
'''Graphics and animations within game'''
def DrawGameState(screen, gs):
    DrawBoard(screen) #draw squares on the board
    DrawPieces(screen, gs.board) #draw pieces on top of those squares

def DrawBoard(screen):
    colors = [p.Color("white"), p.Color(160,110,60)]
    for r in range(DIMENSION):
        for c in range(DIMENSION):
            color = colors[((r+c) % 2)]
            p.draw.rect(screen, color, p.Rect(c*SQ_SIZE, r*SQ_SIZE, SQ_SIZE, SQ_SIZE))
def DrawPieces(screen, board):
    pass
    for r in range(DIMENSION):
        for c in range(DIMENSION):
            piece = board[r][c]
            if piece != "--":
                screen.blit(IMAGES[piece], p.Rect(c*SQ_SIZE, r*SQ_SIZE, SQ_SIZE, SQ_SIZE))
if __name__ == "__main__":
    main()