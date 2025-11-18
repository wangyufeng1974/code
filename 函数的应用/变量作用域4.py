x = 10
print('x的初始值是，', x)


def func1():
    global x
    x = 100
    print('在函数内部，修改了x的值为：', x)


func1()
print('由于在函数内部，使用了global声明，然后修改了x的值，所以在函数外部，x的值是：', x)
