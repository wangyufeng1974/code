# 通过参数向函数传递需要处理的数据
def gen_fib(length):
    fib = [0 , 1]
    for i in range(length - 2):
        fib.append(fib[-1] + fib[-2])
    return fib


for i in [5 , 6 , 7 , 8 , 9]:
    result = gen_fib(i)
    print(result)
