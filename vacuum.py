"""Q2: Clean rooms arranged in a line.
Find the leftmost and rightmost dirty rooms. Visit the nearer end first,
then travel to the other end, cleaning dirty rooms along the way.
"""


def vacuum(rooms):
    if rooms.count('vacuum') != 1:
        raise ValueError("Use exactly one vacuum room.")
    if any(room not in ('vacuum', 'dust', 'clean') for room in rooms):
        raise ValueError("Allowed states: vacuum, dust, clean.")
    position = rooms.index('vacuum')
    rooms = rooms.copy()
    rooms[position] = 'clean'
    print("Start in room", position + 1)
    dirty = [i for i in range(len(rooms)) if rooms[i] == 'dust']
    if not dirty:
        print("All rooms are already clean.")
        return rooms

    left, right = min(dirty), max(dirty)
    if abs(position - left) <= abs(position - right):
        targets = [left, right]
    else:
        targets = [right, left]

    for target in targets:
        while position != target:
            step = 1 if target > position else -1
            position += step
            print("Move to room", position + 1)
            if rooms[position] == 'dust':
                rooms[position] = 'clean'
                print("Clean room", position + 1)
    print("All rooms are clean:", rooms)
    return rooms


if __name__ == "__main__":
    rooms = input("Enter states, e.g. dust clean vacuum dust: ").split()
    vacuum(rooms)
