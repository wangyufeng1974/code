"""
使用函数计算斐波那契数列
"""


def gen_fib():
    fib = [0 , 1]
    length = int(input("请输入数列长度："))
    for i in range(length - 2):
        fib.append(fib[-1] + fib[-2])
    return fib


result=gen_fib()
new_nums=[i*2 for i in result]  # 如果函数中不用return返回结果，则函数默认返回None
print(new_nums)
