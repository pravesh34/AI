"""Q13: Choose washing time from dirt and clothes quantity.
Each input ranges from 0 to 10 and can be partly low, medium, or high.
The rules suggest times; their weighted average is the final time.
"""

def membership(x):
    return [
        max(0, (5 - x) / 5),
        max(0, 1 - abs(x - 5) / 5),
        max(0, (x - 5) / 5)
    ]


def washing_time(dirt, clothes):
    d = membership(dirt)
    c = membership(clothes)

    rules = [
        [10, 20, 30],
        [20, 30, 40],
        [30, 40, 50]
    ]

    total = weight = 0

    for i in range(3):
        for j in range(3):
            strength = min(d[i], c[j])
            total += strength * rules[i][j]
            weight += strength

    return total / weight


dirt = float(input("Dirt level (0-10): "))
clothes = float(input("Clothes quantity (0-10): "))

print("Washing time:", round(washing_time(dirt, clothes), 2), "minutes")