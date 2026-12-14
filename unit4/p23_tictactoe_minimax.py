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
