import math

minimax_nodes = 0
alphabeta_nodes = 0


def minimax(node, maximizing):
    global minimax_nodes
    minimax_nodes += 1
    if not isinstance(node, list):
        return node
    values = [minimax(child, not maximizing) for child in node]
    return max(values) if maximizing else min(values)


def alphabeta(node, maximizing, alpha, beta, depth=0, trace=None):
    global alphabeta_nodes
    alphabeta_nodes += 1
    if not isinstance(node, list):
        return node
    if maximizing:
        value = -math.inf
        for index, child in enumerate(node):
            value = max(value, alphabeta(child, False, alpha, beta, depth + 1, trace))
            alpha = max(alpha, value)
            if alpha >= beta:
                if trace is not None and len(node) - index - 1 > 0:
                    trace.append(f"{'  ' * depth}prune {len(node) - index - 1} branch(es) at MAX node (alpha={alpha}, beta={beta})")
                break
        return value
    value = math.inf
    for index, child in enumerate(node):
        value = min(value, alphabeta(child, True, alpha, beta, depth + 1, trace))
        beta = min(beta, value)
        if alpha >= beta:
            if trace is not None and len(node) - index - 1 > 0:
                trace.append(f"{'  ' * depth}prune {len(node) - index - 1} branch(es) at MIN node (alpha={alpha}, beta={beta})")
            break
    return value


def count_leaves(node):
    if not isinstance(node, list):
        return 1
    return sum(count_leaves(child) for child in node)


WIN_LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]
ttt_mm = 0
ttt_ab = 0


def ttt_winner(b):
    for x, y, z in WIN_LINES:
        if b[x] != " " and b[x] == b[y] == b[z]:
            return b[x]
    return None


def ttt_minimax(b, player):
    global ttt_mm
    ttt_mm += 1
    w = ttt_winner(b)
    if w:
        return 1 if w == "X" else -1
    free = [i for i, c in enumerate(b) if c == " "]
    if not free:
        return 0
    results = []
    for m in free:
        b[m] = player
        results.append(ttt_minimax(b, "O" if player == "X" else "X"))
        b[m] = " "
    return max(results) if player == "X" else min(results)


def ttt_alphabeta(b, player, alpha, beta):
    global ttt_ab
    ttt_ab += 1
    w = ttt_winner(b)
    if w:
        return 1 if w == "X" else -1
    free = [i for i, c in enumerate(b) if c == " "]
    if not free:
        return 0
    if player == "X":
        value = -math.inf
        for m in free:
            b[m] = "X"
            value = max(value, ttt_alphabeta(b, "O", alpha, beta))
            b[m] = " "
            alpha = max(alpha, value)
            if alpha >= beta:
                break
        return value
    value = math.inf
    for m in free:
        b[m] = "O"
        value = min(value, ttt_alphabeta(b, "X", alpha, beta))
        b[m] = " "
        beta = min(beta, value)
        if alpha >= beta:
            break
    return value


if __name__ == "__main__":
    tree = [[[3, 5], [6, 9]], [[1, 2], [0, -1]]]
    print(f"Game tree 1: depth 3, {count_leaves(tree)} leaves")
    mm_value = minimax(tree, True)
    trace = []
    ab_value = alphabeta(tree, True, -math.inf, math.inf, 0, trace)
    print(f"  Min-Max value = {mm_value}, nodes visited = {minimax_nodes}")
    print(f"  Alpha-Beta value = {ab_value}, nodes visited = {alphabeta_nodes}")
    for line in trace:
        print("   ", line)
    print()

    minimax_nodes = 0
    alphabeta_nodes = 0
    tree2 = [
        [[3, 12, 8], [2, 4, 6], [14, 5, 2]],
        [[1, 7, 9], [10, 11, 13], [4, 0, 15]],
        [[6, 2, 3], [9, 8, 1], [5, 14, 7]],
    ]
    print(f"Game tree 2: depth 3, {count_leaves(tree2)} leaves")
    mm_value = minimax(tree2, True)
    trace = []
    ab_value = alphabeta(tree2, True, -math.inf, math.inf, 0, trace)
    print(f"  Min-Max value = {mm_value}, nodes visited = {minimax_nodes}")
    print(f"  Alpha-Beta value = {ab_value}, nodes visited = {alphabeta_nodes}")
    for line in trace:
        print("   ", line)
    print()

    start = ["X", " ", " ", " ", "O", " ", " ", " ", " "]
    v1 = ttt_minimax(list(start), "X")
    v2 = ttt_alphabeta(list(start), "X", -math.inf, math.inf)
    print("Tic-Tac-Toe position with X in a corner and O in the centre, X to move")
    print(f"  Min-Max value = {v1}, nodes visited = {ttt_mm}")
    print(f"  Alpha-Beta value = {v2}, nodes visited = {ttt_ab}")
    print(f"  Nodes saved: {ttt_mm - ttt_ab} ({100 * (ttt_mm - ttt_ab) / ttt_mm:.1f}%)")

# OUTPUT:
#
# Game tree 1: depth 3, 8 leaves
#   Min-Max value = 5, nodes visited = 15
#   Alpha-Beta value = 5, nodes visited = 11
#         prune 1 branch(es) at MAX node (alpha=6, beta=5)
#       prune 1 branch(es) at MIN node (alpha=5, beta=2)
#
# Game tree 2: depth 3, 27 leaves
#   Min-Max value = 9, nodes visited = 40
#   Alpha-Beta value = 9, nodes visited = 28
#         prune 2 branch(es) at MAX node (alpha=14, beta=6)
#         prune 2 branch(es) at MAX node (alpha=10, beta=9)
#       prune 2 branch(es) at MIN node (alpha=9, beta=6)
#
# Tic-Tac-Toe position with X in a corner and O in the centre, X to move
#   Min-Max value = 0, nodes visited = 7332
#   Alpha-Beta value = 0, nodes visited = 844
#   Nodes saved: 6488 (88.5%)
