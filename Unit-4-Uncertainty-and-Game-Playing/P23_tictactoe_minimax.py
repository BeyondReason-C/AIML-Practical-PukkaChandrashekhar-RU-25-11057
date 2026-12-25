# Practical 23: Tic-Tac-Toe with Min-Max

from functools import lru_cache

LINES = [(0,1,2), (3,4,5), (6,7,8), (0,3,6), (1,4,7), (2,5,8), (0,4,8), (2,4,6)]


def winner(b):
    for i, j, k in LINES:
        if b[i] != " " and b[i] == b[j] == b[k]:
            return b[i]
    return None


@lru_cache(maxsize=None)
def minimax(b, player):
    """Return (score, move). X maximises, O minimises."""
    w = winner(b)
    if w:
        return (1 if w == "X" else -1), None
    if " " not in b:
        return 0, None
    nxt = "O" if player == "X" else "X"
    results = [(minimax(b[:i] + player + b[i+1:], nxt)[0], i) for i, c in enumerate(b) if c == " "]
    return (max if player == "X" else min)(results, key=lambda r: r[0])


def show(b):
    print("\n".join("|".join(b[i:i+3]) for i in (0, 3, 6)), end="\n\n")


board, player = " " * 9, "X"
while not winner(board) and " " in board:     # agent plays both sides
    move = minimax(board, player)[1]
    board = board[:move] + player + board[move+1:]
    show(board)
    player = "O" if player == "X" else "X"
print("Winner:", winner(board) or "Draw")
