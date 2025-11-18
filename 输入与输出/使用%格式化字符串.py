pi = 3.14159265
print('圆周率的值是%f' % pi)  # 将输出圆周率的值是3.141593，不指定浮点数据的小数点位数，默认为6
print('圆周率的值是%6.2f' % pi)

age = 18
print('我的年龄是%20d %7.2f岁' % (age, age))   # 将输出我的年龄是 18个空格+18岁
print('我的年龄是%-20d岁' % age)  # 将输出我的年龄是 18+18个空格岁
print('我的年龄是%020d岁' % age)
print('我的年龄是%020f岁' % age)

name = 'Python'
print('我爱%s' % name)
print('我爱%30s' % name)

