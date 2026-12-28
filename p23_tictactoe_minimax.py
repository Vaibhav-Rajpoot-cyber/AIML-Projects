WIN_LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]

nodes_visited = 0


def winner(board):
    for a, b, c in WIN_LINES:
        if board[a] != " " and board[a] == board[b] == board[c]:
            return board[a]
    return None


def moves(board):
    return [i for i, cell in enumerate(board) if cell == " "]


def minimax(board, player):
    global nodes_visited
    nodes_visited += 1
    w = winner(board)
    if w == "X":
        return 1
    if w == "O":
        return -1
    if not moves(board):
        return 0
    scores = []
    for m in moves(board):
        board[m] = player
        scores.append(minimax(board, "O" if player == "X" else "X"))
        board[m] = " "
    return max(scores) if player == "X" else min(scores)


def best_move(board, player):
    best, best_score = None, None
    for m in moves(board):
        board[m] = player
        score = minimax(board, "O" if player == "X" else "X")
        board[m] = " "
        if best is None or (player == "X" and score > best_score) or (player == "O" and score < best_score):
            best, best_score = m, score
    return best, best_score


def show(board):
    for r in range(3):
        print(" " + " | ".join(board[3 * r:3 * r + 3]))
        if r < 2:
            print("---+---+---")
    print()


def play(board, player):
    global nodes_visited
    while winner(board) is None and moves(board):
        nodes_visited = 0
        move, score = best_move(board, player)
        board[move] = player
        print(f"{player} plays square {move + 1} (minimax value {score}, nodes searched {nodes_visited})")
        show(board)
        player = "O" if player == "X" else "X"
    w = winner(board)
    print("Result:", f"{w} wins" if w else "draw")


if __name__ == "__main__":
    print("Game 1: perfect play from an empty board\n")
    play([" "] * 9, "X")

    print("\nGame 2: X to move in a mid-game position\n")
    position = ["X", "O", "X",
                " ", "O", " ",
                " ", " ", " "]
    show(position)
    play(position, "X")

# OUTPUT:
#
# Game 1: perfect play from an empty board
#
# X plays square 1 (minimax value 0, nodes searched 549945)
#  X |   |
# ---+---+---
#    |   |
# ---+---+---
#    |   |
#
# O plays square 5 (minimax value 0, nodes searched 59704)
#  X |   |
# ---+---+---
#    | O |
# ---+---+---
#    |   |
#
# X plays square 2 (minimax value 0, nodes searched 7331)
#  X | X |
# ---+---+---
#    | O |
# ---+---+---
#    |   |
#
# O plays square 3 (minimax value 0, nodes searched 934)
#  X | X | O
# ---+---+---
#    | O |
# ---+---+---
#    |   |
#
# X plays square 7 (minimax value 0, nodes searched 197)
#  X | X | O
# ---+---+---
#    | O |
# ---+---+---
#  X |   |
#
# O plays square 4 (minimax value 0, nodes searched 46)
#  X | X | O
# ---+---+---
#  O | O |
# ---+---+---
#  X |   |
#
# X plays square 6 (minimax value 0, nodes searched 13)
#  X | X | O
# ---+---+---
#  O | O | X
# ---+---+---
#  X |   |
#
# O plays square 8 (minimax value 0, nodes searched 4)
#  X | X | O
# ---+---+---
#  O | O | X
# ---+---+---
#  X | O |
#
# X plays square 9 (minimax value 0, nodes searched 1)
#  X | X | O
# ---+---+---
#  O | O | X
# ---+---+---
#  X | O | X
#
# Result: draw
#
# Game 2: X to move in a mid-game position
#
#  X | O | X
# ---+---+---
#    | O |
# ---+---+---
#    |   |
#
# X plays square 8 (minimax value 0, nodes searched 205)
#  X | O | X
# ---+---+---
#    | O |
# ---+---+---
#    | X |
#
# O plays square 4 (minimax value 0, nodes searched 60)
#  X | O | X
# ---+---+---
#  O | O |
# ---+---+---
#    | X |
#
# X plays square 6 (minimax value 0, nodes searched 13)
#  X | O | X
# ---+---+---
#  O | O | X
# ---+---+---
#    | X |
#
# O plays square 9 (minimax value 0, nodes searched 4)
#  X | O | X
# ---+---+---
#  O | O | X
# ---+---+---
#    | X | O
#
# X plays square 7 (minimax value 0, nodes searched 1)
#  X | O | X
# ---+---+---
#  O | O | X
# ---+---+---
#  X | X | O
#
# Result: draw
