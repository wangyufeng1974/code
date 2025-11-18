quantity = 24  # quantity 数量
price = 17.29  # price 价格
print('数量', quantity)
print('价格', price)
print('数量%10d' % quantity)  # %10d表示按照整型数据输出，宽度是10，变量右对齐
print('价格%10.2f' % price)   # %10.2f表示按照浮点型数据输出，宽度是10，小数位数2位，变量右对齐
print('quantity%-10d' % quantity)  # %10d表示按照整型数据输出，宽度是10，变量右对齐
print('price%-10.2f' % price)   # %10.2f表示按照浮点型数据输出，宽度是10，小数位数2位，变量右对齐
