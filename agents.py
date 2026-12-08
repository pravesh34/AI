"""Q3: Compare four ways a vacuum can choose its next action.
Rooms form a ring. The agent can move left or right around it.
The starting position and room cleanliness are stored separately.
"""


def move(position, target, n):
    right = (target - position) % n
    left = (position - target) % n
    step = 1 if right <= left else -1
    while position != target:
        position = (position + step) % n
        print("Move to room", position + 1)
    return position


def clean(rooms, position):
    if rooms[position] == 'dust':
        rooms[position] = 'clean'
        print("Clean room", position + 1)


def simple_reflex(rooms, position):
    # Policy uses current dirt perception only: dirty -> suck; clean -> right.
    # The simulator allows n moves, enough for a complete ring tour.
    n = len(rooms)
    moves = 0
    while moves < n:
        if rooms[position] == 'dust':
            clean(rooms, position)
        else:
            position = (position + 1) % n
            print("Move right to room", position + 1)
            moves += 1
    print("Final rooms:", rooms)
    return rooms


def model_based(rooms, position):
    memory = {}  # Stores the observed/updated state of each visited room.
    n = len(rooms)
    while True:
        memory[position] = rooms[position]
        if memory[position] == 'dust':
            clean(rooms, position)
            memory[position] = 'clean'
        if len(memory) == n and all(s == 'clean' for s in memory.values()):
            break
        position = (position + 1) % n
        print("Move right to room", position + 1)
    print("Memory:", memory)
    return rooms


def goal_based(rooms, position):
    # Goal: every room is clean. Assumes the full dirt map is available.
    while 'dust' in rooms:
        target = rooms.index('dust')
        print("Goal: clean room", target + 1)
        position = move(position, target, len(rooms))
        clean(rooms, position)
    print("Goal reached:", rooms)
    return rooms


def utility_based(rooms, position):
    # Utility = cleaning reward - movement cost - cleaning energy cost.
    n = len(rooms)
    while 'dust' in rooms:
        dirty = [i for i in range(n) if rooms[i] == 'dust']
        def utility(target):
            distance = min((target - position) % n, (position - target) % n)
            return 10 - distance - 1
        target = max(dirty, key=utility)
        print("Choose room", target + 1, "with utility", utility(target))
        position = move(position, target, n)
        clean(rooms, position)
    print("Final rooms:", rooms)
    return rooms


if __name__ == "__main__":
    rooms = ['dust', 'clean', 'dust', 'clean', 'dust']
    start = 1
    for agent in [simple_reflex, model_based, goal_based, utility_based]:
        print("\n" + agent.__name__)
        agent(rooms.copy(), start)
