import random

choice = ['石头', '剪子', '布']
menu = '''
                猜拳游戏2.0
            ----------------
                0.石头      
                1.剪子      
                2. 布       
            ----------------
'''
print(menu)

choice_number = int(input('请选择（1、2、3）：'))
player_choice = choice[choice_number]
computer_choice = random.choice(choice)
player_win_list = [['石头', '剪子'], ['剪子', '布'], ['布', '石头']]
computer_win_list = [['剪子', '石头'], ['布', '剪子'], ['石头', '布']]
if [player_choice, computer_choice] in player_win_list:
    print(f'玩家出{player_choice}，电脑出{computer_choice}，玩家赢。')
elif [player_choice, computer_choice] in computer_win_list:
    print(f'玩家出{player_choice}，电脑出{computer_choice}，电脑赢。')
else:
    print(f'玩家出{player_choice}，电脑出{computer_choice}，平局。')
