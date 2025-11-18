a = 1
b = 1
for i in range(1, 11):
    print(f'第{i}个月有{a}对兔子')
    a, b = b, a + b
