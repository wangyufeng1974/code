def jiecheng(n):
    f = 1
    for i in range(1, n + 1):
        f = f * i
    return f


s = jiecheng(5) + jiecheng(6) + jiecheng(7) + jiecheng(8) + jiecheng(9)
print(f'5!+6!+7!+8!+9!={s}')
