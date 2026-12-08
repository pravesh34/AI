"""Q7: Solve an 8-puzzle by keeping the k most promising boards.
0 is the empty space. Manhattan distance scores how far tiles are from home.
The search can miss a solution or find a path longer than necessary.
"""

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)


def manhattan(state):
    distance = 0
    for i, tile in enumerate(state):
        if tile != 0:
            target = GOAL.index(tile)
            distance += abs(i // 3 - target // 3) + abs(i % 3 - target % 3)
    return distance


def neighbors(state):
    blank = state.index(0)
    row, column = divmod(blank, 3)
    result = []
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        r, c = row + dr, column + dc
        if 0 <= r < 3 and 0 <= c < 3:
            new = list(state)
            j = 3 * r + c
            new[blank], new[j] = new[j], new[blank]
            result.append(tuple(new))
    return result


def solvable(state):
    tiles = [x for x in state if x != 0]
    inversions = sum(tiles[i] > tiles[j] for i in range(len(tiles))
                     for j in range(i + 1, len(tiles)))
    return inversions % 2 == 0


def beam_search(start, k=3, max_iterations=200):
    if k < 1:
        raise ValueError("Beam width must be positive.")
    if not solvable(start):
        return None, 0
    beam = [start]
    parent = {start: None}
    for iteration in range(max_iterations + 1):
        for state in beam:
            if state == GOAL:
                path = []
                while state is not None:
                    path.append(state)
                    state = parent[state]
                return path[::-1], iteration
        if iteration == max_iterations:
            break
        candidates = {}
        for state in beam:
            for new in neighbors(state):
                if new not in parent:
                    candidates.setdefault(new, state)
        if not candidates:
            break
        beam = sorted(candidates, key=manhattan)[:k]
        for state in beam:
            parent[state] = candidates[state]
    return None, iteration


def display(state):
    for i in range(0, 9, 3):
        print(*state[i:i + 3])
    print()


if __name__ == "__main__":
    initial = (1, 2, 3, 4, 0, 6, 7, 5, 8)
    print("Initial:")
    display(initial)
    print("Goal:")
    display(GOAL)
    path, iterations = beam_search(initial)
    print("Iterations:", iterations)
    if path is None:
        print("Failure: unsolvable puzzle or beam/iteration limit exhausted.")
    else:
        print("Solution path:")
        for state in path:
            display(state)
