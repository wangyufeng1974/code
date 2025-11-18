def print_line():  # 外层定义函数print_line
    print('*******************')

    def print_text():  # 在print_line函数内部嵌套定义print_text函数
        print('hello,world')

    print_text()


print_line()
