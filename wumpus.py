from collections import deque


def get_neighbors(cell, n):
    row, col = cell
    moves = [
        (row - 1, col),  # up
        (row + 1, col),  # down
        (row, col - 1),  # left
        (row, col + 1),  # right
    ]
    valid = []
    for r, c in moves:
        if 0 <= r < n and 0 <= c < n:
            valid.append((r, c))
    return valid


def is_safe(cell, wumpus, pits):
    return cell != wumpus and cell not in pits


def get_percepts(cell, n, gold, wumpus, pits):
    adjacent = get_neighbors(cell, n)
    percepts = []

    if wumpus in adjacent:
        percepts.append("Stench")

    for spot in adjacent:
        if spot in pits:
            percepts.append("Breeze")
            break

    if cell == gold:
        percepts.append("Glitter")

    if not percepts:
        percepts.append("None")

    return percepts


def find_safe_path(n, start, gold, wumpus, pits):
    if not is_safe(start, wumpus, pits):
        return None

    queue = deque([(start, [start])])
    visited = {start}

    while queue:
        current, path = queue.popleft()
        if current == gold:
            return path

        for next_cell in get_neighbors(current, n):
            if is_safe(next_cell, wumpus, pits) and next_cell not in visited:
                visited.add(next_cell)
                queue.append((next_cell, path + [next_cell]))

    return None


def simulate(n, start, gold, wumpus, pits):
    path = find_safe_path(n, start, gold, wumpus, pits)

    if path is None:
        print("Failure: no safe path to the gold.")
        return

    for cell in path:
        clues = get_percepts(cell, n, gold, wumpus, pits)
        print(f"At {cell} -> Percepts: {clues}")

    print("Agent path:", path)
    print("Success: grabbed gold safely.")


if __name__ == "__main__":
    simulate(
        n=4,
        start=(0, 0),
        gold=(3, 3),
        wumpus=(1, 2),
        pits={(2, 0), (2, 2), (3, 0)},
    )