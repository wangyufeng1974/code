for i in range(1, 101):
    n = 0
    for j in range(1, i):
        if i % j == 0:
            n += 1
    if n < 2 and i != 1:
        print(i)
