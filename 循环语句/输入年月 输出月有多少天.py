year = int(input('请输入年份：'))

while True:
    month = int(input('请输入月份：'))
    if month in range(1, 13):
        break
    else:
        print('月份输入错误')

if year % 400 == 0 or year % 100 != 0 and year % 4 == 0:
    is_leap_year = True
else:
    is_leap_year = False

if month in [1, 3, 5, 7, 8, 10, 12]:
    days = 31
elif month in [4, 6, 9, 11]:
    days = 30
else:
    if is_leap_year:
        days = 29
    else:
        days = 28

print(f'{year}年{month}月有{days}天。')
