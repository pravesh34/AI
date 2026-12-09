n = int(input("Enter number of rooms: "))

rooms = []

for i in range(n):
    state = input("Enter room state (V/D/C): ").upper()
    rooms.append(state)

pos = rooms.index('V')

print("\nVacuum starts at room", pos + 1)

for i in range(n):

    if rooms[i] == 'D':
        print("Moving to room", i + 1)
        rooms[i] = 'C'
        print("Cleaning room", i + 1)

print("\nFinal room states:", rooms)
print("All rooms cleaned!")