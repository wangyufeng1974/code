year=int(input('请输入年份'))
month=int(input('请输入月份'))

while True:  # 第3行到第7行，作用是如果用户输入的月份不合法，则重新输入，如果合法则跳出循环
    if month in [1,2,3,4,5,6,7,8,9,10,11,12]:  # 如果月份在1-12的区间内，则跳出死循环
        break
    else:
        month=int(input('月份输入错误，请重新输入:'))

if month in [1,3,5,7,8,10,12]:  # 如果月份在大月列表中，则days为31
    days=31
elif month in [4,6,9,11]:  # 如果月份在小月列表中，则days为30
    days=30
else:
    if year%400==0 or year%4==0 and year%100!=0:  # 判断是否为闰年
        days=29  # 闰年的2月有29天
    else:
        days=28  # 平年的2月有28天

print(f'{year}年{month}月有{days}天。')
