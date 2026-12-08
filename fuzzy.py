"""Q13: Choose washing time from dirt and clothes quantity.
Each input ranges from 0 to 10 and can be partly low, medium, or high.
The rules suggest times; their weighted average is the final time.
"""


def memberships(x):
    return {
        'low': max(0, (5 - x) / 5),
        'medium': max(0, 1 - abs(x - 5) / 5),
        'high': max(0, (x - 5) / 5)
    }


def washing_time(dirt, quantity):
    if not (0 <= dirt <= 10 and 0 <= quantity <= 10):
        raise ValueError("Both inputs must be between 0 and 10.")
    d = memberships(dirt)
    q = memberships(quantity)
    # Rows: dirt low/medium/high; columns: quantity low/medium/high.
    rules = [[10, 20, 30], [20, 30, 40], [30, 40, 50]]  # Minutes
    labels = ['low', 'medium', 'high']
    numerator = denominator = 0
    for i, dirt_set in enumerate(labels):
        for j, quantity_set in enumerate(labels):
            strength = min(d[dirt_set], q[quantity_set])
            numerator += strength * rules[i][j]
            denominator += strength
    return numerator / denominator


if __name__ == "__main__":
    try:
        dirt = float(input("Dirt level (0-10): "))
        quantity = float(input("Clothes quantity (0-10): "))
        print("Washing time:", round(washing_time(dirt, quantity), 2), "minutes")
    except ValueError as error:
        print("Invalid input:", error)
