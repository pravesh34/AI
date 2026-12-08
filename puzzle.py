"""Q10: Solve an 8-puzzle with the fewest moves, up to a depth limit.
Try paths of length 0, then 1, then 2, until the goal is found.
The 8-puzzle has no opponent, so this is single-player search rather
than standard two-player Minimax. Check this interpretation for your exam.
"""

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)
INF = float('inf')


def neighbors(state):
    blank = state.index(0)
    row, column = divmod(blank, 3)
    result = []
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        r, c = row + dr, column + dc
        if 0 <= r < 3 and 0 <= c < 3:
            new = list(state)
            j = r * 3 + c
            new[blank], new[j] = new[j], new[blank]
            result.append(tuple(new))
    return result


def single_player_minimax(state, depth, path):
    if state == GOAL:
        return 0, path
    if depth == 0:
        return INF, None
    best_cost, best_path = INF, None
    for child in neighbors(state):
        if child not in path:
            cost, answer = single_player_minimax(child, depth - 1, path + [child])
            if 1 + cost < best_cost:
                best_cost, best_path = 1 + cost, answer
    return best_cost, best_path


def solve(start, max_depth=12):
    tiles = [x for x in start if x != 0]
    inversions = sum(tiles[i] > tiles[j] for i in range(8) for j in range(i + 1, 8))
    if inversions % 2:
        return None, INF
    for depth in range(max_depth + 1):
        cost, path = single_player_minimax(start, depth, [start])
        if path is not None:
            return path, cost
    return None, INF


if __name__ == "__main__":
    initial = (1, 2, 3, 4, 0, 6, 7, 5, 8)
    path, cost = solve(initial)
    print("Single-player minimum-cost search; no adversarial player.")
    if path is None:
        print("Failure: unsolvable puzzle or no solution within depth limit.")
    else:
        print("Optimal number of moves:", cost)
        for step, state in enumerate(path):
            print("Step", step)
            for i in range(0, 9, 3):
                print(*state[i:i + 3])
            print()
