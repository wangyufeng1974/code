import random
number = random.randint(1,100)
n = 1
while True:
    answer = int(input('我这儿有一个数，是从1到100，你猜：'))
    if answer == number:
        print("恭喜你！猜对了")
        break
    elif answer > number:
        print("猜大了，小一些")
    else:
        print("猜小了，大一些")
    n += 1
if n > 7:
    print("你继续努力吧")
else:
    print('你真棒！')