# Practical 24: Alpha-Beta Pruning

TREE = [[[3, 5], [6, 9]], [[1, 2], [0, -1]], [[7, 4], [8, 6]]]


def minimax(node, is_max, count):
    if isinstance(node, int):
        count[0] += 1
        return node
    values = [minimax(c, not is_max, count) for c in node]
    return max(values) if is_max else min(values)


def alphabeta(node, is_max, alpha, beta, count):
    if isinstance(node, int):
        count[0] += 1
        return node
    best = float("-inf") if is_max else float("inf")
    for child in node:
        value = alphabeta(child, not is_max, alpha, beta, count)
        if is_max:
            best = max(best, value)
            alpha = max(alpha, best)
        else:
            best = min(best, value)
            beta = min(beta, best)
        if alpha >= beta:
            break
    return best


a, b = [0], [0]
print("Min-Max value:", minimax(TREE, True, a), "leaves checked:", a[0])
print("Alpha-Beta value:", alphabeta(TREE, True, float("-inf"), float("inf"), b), "leaves checked:", b[0])
