import random

person = input('请输入你的出拳:石头/剪子/布：')
computer = random.choice(['石头', '剪子', '布'])

if person == '石头':
    if computer == '剪子':
        print(f'你出的是{person},我出的是{computer}, 你赢了😒')
    elif computer == '布':
        print(f'你出的是{person},我出的是{computer},你输了!😊')
    else:
        print(f'你出的是{person},我出的是{computer},咱俩打平了！😔')
elif person == '布':
    if computer == '剪子':
        print(f'你出的是{person},我出的是{computer}, 你输了😊')
    elif computer == '石头':
        print(f'你出的是{person},我出的是{computer},你赢了!😒')
    else:
        print(f'你出的是{person},我出的是{computer},咱俩打平了！😔')
else:
    if computer == '石头':
        print(f'你出的是{person},我出的是{computer}, 你赢了😒')
    elif computer == '布':
        print(f'你出的是{person},我出的是{computer},你输了!😊')
    else:
        print(f'你出的是{person},我出的是{computer},咱俩打平了！😔')
