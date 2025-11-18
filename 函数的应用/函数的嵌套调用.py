def fac(n):
    s = 1
    for i in range(1, n+1):
        s = s * i
    return s


def sum_fac(n):
    s = 0
    for i in range(1,n+1):
        s = s + fac(i)
    return s


print(sum_fac(10))
