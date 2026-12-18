# this is the driver file handling input and current game state object
import pygame as p
from engine import GameState
from engine import Move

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
    validMoves = gs.getAllPossibleMoves()
    moveMade = False #flag variable for when a move is made
    loadImages() #only once before while loop
    running = True
    sq_selected = () #no square is selected initially, keep track of the last click of the user (tuple: (row, col))
    player_clicks = [] #keep track of player clicks (two tuples: [(6,4), (4,4)])

    while running:
        for e in p.event.get():
            if e.type == p.QUIT:
                running = False
            #mouse handler
            elif e.type == p.MOUSEBUTTONDOWN:
                location = p.mouse.get_pos() #(x,y) location of mouse
                col = location[0]//SQ_SIZE
                row = location[1]//SQ_SIZE
                if sq_selected == (row,col): #user clicked the same square twice
                    sq_selected = ()
                    player_clicks = []
                else:
                    sq_selected = (row, col)
                    player_clicks.append(sq_selected) #append for both 1st and 2nd clicks
                if len(player_clicks) == 2: #after 2nd click
                    move = Move(player_clicks[0], player_clicks[1], gs.board)
                    if move in validMoves:
                        gs.makeMove(move)
                        moveMade = True
                    print(move.getChessNotation())
                    sq_selected = () #reset user clicks
                    player_clicks = []
            if moveMade:
                validMoves = gs.getAllPossibleMoves()
                moveMade = False
            #key handler
            elif e.type == p.KEYDOWN:  
                if e.key == p.K_z: #undo when 'z' is pressed
                    gs.undoMove()
                    moveMade = True
                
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