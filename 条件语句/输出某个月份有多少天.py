month=int(input('请输入月份：'))
match month:
    case 1|3|5|7|8|10|12:
        print(f'{month}月有31天')
    case 4|6|9|11:
        print(f'{month}月有30天')
    case 2:
        print(f'{month}月有28天,或29天')
    case _:
        print('输入错误')


