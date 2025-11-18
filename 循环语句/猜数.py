import random
a=random.randint(1,100)
n=1
while True:
    answer=int(input('我这里有一个100以内的整数，您猜是？'))
    if answer>a:
        print('猜大了，小一些')
    elif answer<a:
        print('猜小了，大一些！')
    else:
        print('恭喜，猜对了')
        break
    n+=1
if n<=7:
    print('你真聪明！')
else:
    print('猜数技巧不对！')