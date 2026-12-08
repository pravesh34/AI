"""Q12: Find a safe path to the gold on a known map.
BFS checks nearby cells first while avoiding the Wumpus and pits.
As the agent walks, print its clues: stench, breeze, or glitter.
Coordinates are (row, column); the hazards are already known.
"""
from collections import deque


def neighbors(cell, n):
    row, column = cell
    return [(r, c) for r, c in [(row - 1, column), (row + 1, column),
                               (row, column - 1), (row, column + 1)]
            if 0 <= r < n and 0 <= c < n]


def safe_path(n, start, gold, wumpus, pits):
    hazards = set(pits) | {wumpus}
    if start in hazards:
        return None
    queue = deque([(start, [start])])
    visited = {start}
    while queue:
        cell, path = queue.popleft()
        if cell == gold:
            return path
        for new in neighbors(cell, n):
            if new not in hazards and new not in visited:
                visited.add(new)
                queue.append((new, path + [new]))
    return None


def simulate(n, start, gold, wumpus, pits):
    path = safe_path(n, start, gold, wumpus, pits)
    if path is None:
        print("Failure: no safe path to the gold.")
        return None
    for cell in path:
        adjacent = neighbors(cell, n)
        percepts = []
        if wumpus in adjacent:
            percepts.append('Stench')
        if any(p in adjacent for p in pits):
            percepts.append('Breeze')
        if cell == gold:
            percepts.append('Glitter')
        print("At", cell, "Percepts:", percepts or ['None'])
    print("Agent path:", path)
    print("Success: grabbed gold safely.")
    return path


if __name__ == "__main__":
    simulate(n=4, start=(0, 0), gold=(3, 3),
             wumpus=(1, 2), pits={(2, 0), (2, 2), (3, 0)})
