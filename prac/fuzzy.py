def washing_machine(dirt,clothes):
    if dirt<=3:
        low_dirt=1
    elif dirt<=5:
        low_dirt= (5-dirt)/2
    else:
        low_dirt=0

    if dirt<=3:
        medium_dirt=0
    elif dirt<=5:
        medium_dirt=(dirt-3)/2
    elif dirt <=7:
        medium_dirt=(7-dirt)/2
    else:
        medium_dirt=0

    if dirt<=5:
        high_dirt=0
    elif dirt<=7:
        high_dirt=(dirt-5)/2
    else:
        high_dirt =1

    # Step 2: Clothes membership

    if clothes <= 3:
        low_clothes = 1
    elif clothes <= 5:
        low_clothes = (5 - clothes) / 2
    else:
        low_clothes = 0

    if clothes <= 3:
        high_clothes = 0
    elif clothes <= 5:
        high_clothes = (clothes - 3) / 2
    else:
        high_clothes = 1
    rules = [
        (low_dirt, low_clothes, 20),
        (low_dirt, high_clothes, 30),
        (medium_dirt, low_clothes, 35),
        (medium_dirt, high_clothes, 50),
        (high_dirt, low_clothes, 55),
        (high_dirt, high_clothes, 70)
    ]

    num=0
    den=0
    for d,c,t in rules:
        strength=min(d,c)
        num+=strength*t
        den+=strength

    if den==0:
        return 0
    return num/den


dirt = float(input("Enter dirt level (0-10): "))
clothes = float(input("Enter clothes quantity (0-10): "))

if 0 <= dirt <= 10 and 0 <= clothes <= 10:
    time = washing_machine(dirt, clothes)
    print("Washing time:", round(time, 2), "minutes")
else:
    print("Invalid input")
