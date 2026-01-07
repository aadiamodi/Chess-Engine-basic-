import pygame as p
import Chessengine
import MoveFinder  # Renamed from MoveFinder to match your previous file
import os

WIDTH = HEIGHT = 512
DIMENSION = 8
SQSIZE = HEIGHT // DIMENSION
MAX_FPS = 45
IMAGES = {}

def load_images():
    pieces = ["wp", "wR", "wN", "wB", "wK", "wQ", "bp", "bR", "bN", "bB", "bK", "bQ"]
    # Update this path to your local directory or use relative paths
    base_path = r"C:\All files\Chesspieces" 
    for piece in pieces:
        path = os.path.join(base_path, piece + ".png")
        try:
            img = p.image.load(path)
        except Exception as e:
            img = p.Surface((SQSIZE, SQSIZE))
            img.fill(p.Color("red" if piece[0] == 'b' else "pink"))
        IMAGES[piece] = p.transform.scale(img, (SQSIZE, SQSIZE))

def main():
    p.init()
    screen = p.display.set_mode((WIDTH, HEIGHT))
    p.display.set_caption("PyChess")
    clock = p.time.Clock()
    gs = Chessengine.GameState()
    
    validMoves = gs.getValidMoves() 
    moveMade = False
    animate = False
    load_images()
    running = True
    sqSelected = ()  
    playerClicks = [] 
    gameOver = False
    
    # Set playerOne to True for Human, False for AI (White)
    # Set playerTwo to True for Human, False for AI (Black)
    playerOne = True 
    playerTwo = False 
    
    while running:
        humanTurn = (gs.whiteToMove and playerOne) or (not gs.whiteToMove and playerTwo)
        for e in p.event.get():
            if e.type == p.QUIT:
                running = False
            
            elif e.type == p.MOUSEBUTTONDOWN:
                if not gameOver and humanTurn:
                    location = p.mouse.get_pos()
                    col = location[0] // SQSIZE
                    row = location[1] // SQSIZE

                    if sqSelected == (row, col):
                        sqSelected = ()
                        playerClicks = []
                    else:
                        sqSelected = (row, col)
                        playerClicks.append(sqSelected)

                    if len(playerClicks) == 2:
                        move = Chessengine.Move(playerClicks[0], playerClicks[1], gs.board)
                        for i in range(len(validMoves)):
                            if move == validMoves[i]:
                                gs.makeMove(validMoves[i])
                                moveMade = True
                                animate = True    
                                sqSelected = ()
                                playerClicks = []
                        if not moveMade:
                            playerClicks = [sqSelected]

            elif e.type == p.KEYDOWN:
                if e.key == p.K_z: # Undo
                    gs.undoMove()
                    if not (playerOne and playerTwo): # If playing AI, undo twice
                        gs.undoMove()
                    moveMade = True
                    animate = False
                    gameOver = False
                
                if e.key == p.K_r: # Reset
                    gs = Chessengine.GameState()
                    validMoves = gs.getValidMoves()
                    sqSelected = ()
                    playerClicks = []
                    moveMade = False
                    animate = False
                    gameOver = False

        # AI Move Logic
        if not gameOver and not humanTurn:
            AIMove = MoveFinder.findBestMove(gs, validMoves) 
            if AIMove is None:
                AIMove = validMoves[0] if validMoves else None
            
            if AIMove:
                gs.makeMove(AIMove)
                moveMade = True
                animate = True
        
        if moveMade:
            if animate and gs.moveLog:
                animateMove(gs.moveLog[-1], screen, gs.board, clock)
            validMoves = gs.getValidMoves()
            moveMade = False
            animate = False
                
        drawGameState(screen, gs, validMoves, sqSelected)

        if gs.checkmate:
            gameOver = True
            drawText(screen, "Checkmate, " + ("Black" if gs.whiteToMove else "White") + " wins!")
        elif gs.stalemate:
            gameOver = True
            drawText(screen, "Stalemate")

        clock.tick(MAX_FPS)
        p.display.flip()

def highlightSquares(screen, gs, validMoves, sqSelected):
    if sqSelected != ():
        r, c = sqSelected
        if gs.board[r][c][0] == ("w" if gs.whiteToMove else 'b'):
            s = p.Surface((SQSIZE, SQSIZE))
            s.set_alpha(100)
            s.fill(p.Color('blue'))
            screen.blit(s, (c * SQSIZE, r * SQSIZE))
            s.fill(p.Color("yellow"))
            for move in validMoves:
                if move.startRow == r and move.startCol == c:
                    screen.blit(s, (move.endCol * SQSIZE, move.endRow * SQSIZE))

def drawGameState(screen, gs, validMoves, sqSelected):
    drawBoard(screen)
    highlightSquares(screen, gs, validMoves, sqSelected)
    drawPieces(screen, gs.board)

def drawBoard(screen):
    global colors
    colors = [p.Color("white"), p.Color("gray")]
    for r in range(DIMENSION):
        for c in range(DIMENSION):
            color = colors[(r + c) % 2]
            p.draw.rect(screen, color, p.Rect(c * SQSIZE, r * SQSIZE, SQSIZE, SQSIZE))

def drawPieces(screen, board):
    for r in range(DIMENSION):
        for c in range(DIMENSION):
            piece = board[r][c]
            if piece != "--":
                img = IMAGES.get(piece)
                if img:
                    screen.blit(img, p.Rect(c * SQSIZE, r * SQSIZE, SQSIZE, SQSIZE))

def animateMove(move, screen, board, clock):
    global colors
    dR = move.endRow - move.startRow
    dC = move.endCol - move.startCol
    framesPerSquare = 10
    frameCount = (abs(dR) + abs(dC)) * framesPerSquare
    for frame in range(frameCount + 1):
        r, c = (move.startRow + dR * frame / frameCount, move.startCol + dC * frame / frameCount)
        drawBoard(screen)
        drawPieces(screen, board)
        color = colors[(move.endRow + move.endCol) % 2]
        endSquare = p.Rect(move.endCol * SQSIZE, move.endRow * SQSIZE, SQSIZE, SQSIZE)
        p.draw.rect(screen, color, endSquare)
        if move.pieceCaptured != "--":
            if not getattr(move, 'isEnpassantMove', False):
                screen.blit(IMAGES[move.pieceCaptured], endSquare)
        screen.blit(IMAGES[move.pieceMoved], p.Rect(int(c * SQSIZE), int(r * SQSIZE), SQSIZE, SQSIZE))
        p.display.flip()
        clock.tick(60)

def drawText(screen, text):
    font = p.font.SysFont("Arial", 32, True, False)
    textObject = font.render(text, 0, p.Color("Black"))
    textLocation = p.Rect(0, 0, WIDTH, HEIGHT).move(WIDTH/2 - textObject.get_width()/2, HEIGHT/2 - textObject.get_height()/2)
    screen.blit(textObject, textLocation)
    textObject = font.render(text, 0, p.Color("Gray"))
    screen.blit(textObject, textLocation.move(2, 2))

if __name__ == "__main__":
    main()