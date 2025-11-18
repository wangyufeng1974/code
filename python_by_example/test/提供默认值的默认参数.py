def gen_fib(length=10):
    fib = [0 , 1]
    for i in range(length - 2):
        fib.append(fib[-1] + fib[-2])
    return fib


print(gen_fib())  # 不提供实际参数，则使用函数中形式参数的默认值

# for i in [5 , 6 , 7 , 8 , 9]:
#     result = gen_fib(i)
#     print(result)
