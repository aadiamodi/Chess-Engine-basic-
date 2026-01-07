import random

pieceValue = {"K": 0, "Q": 9, "R": 5, "B": 3.15, "N": 3, "p": 1}
CHECKMATE = 10000
STALEMATE = 0
DEPTH = 5
knightBoard = [
    [0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1],
    [0.1, 0.2, 0.2, 0.2, 0.2, 0.2, 0.2, 0.1],
    [0.1, 0.2, 0.5, 0.5, 0.5, 0.5, 0.2, 0.1],
    [0.1, 0.2, 0.5, 0.8, 0.8, 0.5, 0.2, 0.1],
    [0.1, 0.2, 0.5, 0.8, 0.8, 0.5, 0.2, 0.1],
    [0.1, 0.2, 0.5, 0.5, 0.5, 0.5, 0.2, 0.1],
    [0.1, 0.2, 0.2, 0.2, 0.2, 0.2, 0.2, 0.1],
    [0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1]
]

pawnBoard = [
    [8, 8, 8, 8, 8, 8, 8, 8],
    [5, 5, 5, 5, 5, 5, 5, 5],
    [1, 1, 2, 3, 3, 2, 1, 1],
    [0.5, 0.5, 1, 2.5, 2.5, 1, 0.5, 0.5],
    [0, 0, 0, 2, 2, 0, 0, 0],
    [0.5, -0.5, -1, 0, 0, -1, -0.5, 0.5],
    [0.5, 1, 1, -2, -2, 1, 1, 0.5],
    [0, 0, 0, 0, 0, 0, 0, 0]
]

emptyBoard = [[1 for _ in range(8)] for _ in range(8)]
pieceBoard = {"K": emptyBoard, "Q": emptyBoard, "R": emptyBoard, "B": emptyBoard, "N": knightBoard, "p": pawnBoard}

nextMove = None
counter = 0

def score_move_for_sorting(move):
    score = 0
    if move.pieceCaptured != "--":
        score = 100 * pieceValue[move.pieceCaptured[1]] - pieceValue[move.pieceMoved[1]]
    if move.isPawnPromotion:
        score += 900
    return score

def findBestMove(gs, validMoves):
    global nextMove, counter
    nextMove = None
    counter = 0
    random.shuffle(validMoves)
    validMoves.sort(key=score_move_for_sorting, reverse=True)
    negaMaxAlphaBeta(gs, validMoves, DEPTH, -CHECKMATE, CHECKMATE, 1 if gs.whiteToMove else -1)
    print(f"Nodes searched: {counter}")
    return nextMove

def negaMaxAlphaBeta(gs, validMoves, depth, alpha, beta, turnMultiplier):
    global nextMove, counter
    counter += 1

    if gs.checkmate:
        return -CHECKMATE - depth
    if gs.stalemate:
        return STALEMATE

    if depth == 0:
        return turnMultiplier * scoreBoard(gs)

    validMoves.sort(key=score_move_for_sorting, reverse=True)

    maxScore = -CHECKMATE * 2
    for move in validMoves:
        gs.makeMove(move)
        nextMoves = gs.getValidMoves()
        score = -negaMaxAlphaBeta(gs, nextMoves, depth - 1, -beta, -alpha, -turnMultiplier)
        gs.undoMove()

        if score > maxScore:
            maxScore = score
            if depth == DEPTH:
                nextMove = move
        
        alpha = max(alpha, score)
        if alpha >= beta:
            break
            
    return maxScore

def scoreBoard(gs):
    score = 0
    board = gs.board
    for row in range(8):
        for col in range(8):
            square = board[row][col]
            if square != "--":
                piece_type = square[1]
                val = pieceValue[piece_type]
                pst_val = pieceBoard[piece_type][row][col] if square[0] == 'w' else pieceBoard[piece_type][7-row][col]
                
                if square[0] == "w":
                    score += val + pst_val * 0.1
                else:
                    score -= (val + pst_val * 0.1)
    return score