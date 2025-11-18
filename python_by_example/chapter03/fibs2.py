fib = [0, 1]

length = int(input("数列长度: "))
for i in range(length - 2):          # 因为fib数列中已有2个初值
    fib.append(fib[-1] + fib[-2])

print(fib)
