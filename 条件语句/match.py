while True:
    a = eval(input("请输入数a："))
    operator = input("请选择运算：（+、-、*、/）")
    b = eval(input('请输入数b:'))

    match operator:
        case "+":
            print(f'{a}+{b}={a+b}')
        case "-":
            print(f'{a}-{b}={a - b}')
        case "*":
            print(f'{a}*{b}={a * b}')
        case "/":
            if b == 0:
                input('除数不能为0，请重新输入：')
            else:
                print(f'{a}/{b}={a / b}')
        case _:
            print("运算符错误")