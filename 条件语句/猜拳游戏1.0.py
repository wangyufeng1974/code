import random

player_choice = input('玩家输入：石头，剪子，布')
computer_choice = random.choice(['石头', '剪子', '布'])

if player_choice == '石头' and computer_choice == '剪子' or player_choice == '布' and computer_choice == '石头' or \
        player_choice == '剪子' and computer_choice == '布':
    print(f'玩家出{player_choice},电脑出{computer_choice}，玩家赢了！')

elif player_choice == '剪子' and computer_choice == '石头' or player_choice == '布' and computer_choice == '剪子' or \
        player_choice == '石头' and computer_choice == '布':
    print(f'玩家出{player_choice},电脑出{computer_choice}，电脑赢了！')
else:
    print(f'玩家出{player_choice},电脑出{computer_choice},平局')
