for a in range(1, 332):
    for b in range(a+1, 665-a):
        c = 1000 - a - b
        if a**2 + b**2 == c**2:
            print(a * b * c)
            break