n = int(input("Enter number of rooms: "))
rooms = []
for i in range(n):
    state = input("Enter room state (V/D/C): ").upper()
    rooms.append(state)
pos = rooms.index('V')
print("\nVacuum starts at room", pos + 1)

def simple_reflex(rooms):
    pos=0
    for i in range(pos,range(n)):
        if rooms[i]=='D':
            print("Room",i+1,"is dirty")
            rooms[i]='C'
            print("Room",i+1,"cleaned")

def model_based(rooms):
    model=['Unknown']*len(rooms)
    pos=0
    while pos<len(rooms):
        percept=rooms[pos]
        model[pos]=percept
        if percept=='D':
            print("Room",pos+1,"Is dirty")
            rooms[pos]='C'
            model[pos]='C'
            print("Room",pos+1,"Cleaned")
        else:
            print("Room",pos+1,"cleaned")
        if pos < len(rooms)-1:
            pos += 1
            print("Moving to room", pos+1)
        else:
            break
        print("Final rooms:", rooms)
def goal_based(rooms):
    pos = 0

    while 'D' in rooms:

        if rooms[pos] == 'D':
            print("Room", pos+1, "is dirty. Cleaning...")
            rooms[pos] = 'C'
        else:
            print("Room", pos+1, "is clean.")

        if pos < len(rooms)-1:
            pos += 1
            print("Moving to room", pos+1)
        else:
            break

    print("Goal achieved! All rooms are clean.")
    print("Final rooms:", rooms)


