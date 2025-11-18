def printN(n):
    if n == 1:
        print(1)
        return
    printN(n - 1)
    print(n)


printN(5)
