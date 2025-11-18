import random

n = 1
a = random.randint(1, 100)

while True:
    answer = int(input('请输入您猜的数：'))
    if answer > a:
        print('猜大了，小一些')
    elif answer < a:
        print('猜小了，大一些')
    else:
        print('恭喜你，猜对了')
        break
    n = n + 1

if n <= 7:
    print('你真聪明！')
else:
    print('继续努力！')
