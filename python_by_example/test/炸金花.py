from random import shuffle
hua_se=['黑桃','红桃','梅花','方片']
dian_shu=[1,2,3,4,5,6,7,8,9,10,11,12,13]
playcard=[]

# 生成一副扑克牌
for i in hua_se:
    for j in dian_shu:
        playcard.append([i,j])

player1 = []
player2 = []
player3 = []
player4 = []
player5 = []
player1_result=[]
player2_result=[]
player3_result=[]
player4_result=[]
player5_result=[]

def deal(): # 定义发牌函数
    shuffle(playcard) # 把列表随机排序
    for n in range(0, 15, 5):
        player1.append(playcard[n])
        player2.append(playcard[n + 1])
        player3.append(playcard[n + 2])
        player4.append(playcard[n + 3])
        player5.append(playcard[n + 4])
    return(player1,player2,player3,player4,player5)


def judge_player_card(player=[]):  # 定义判断牌型函数
    player_hua_se = []
    player_num = []
    player_result = []
    for card in player:
        player_hua_se.append(card[0])
        player_num.append(card[1])
    player_num.sort()
    if player_num[0] == player_num[1] and player_num[1] == player_num[2]:
        player_result.append(6)
        player_result.append(player_num[2])
    elif player_hua_se[0] == player_hua_se[1] and player_hua_se[1] == player_hua_se[2] and player_hua_se[2] == player_hua_se[0] and player_num[2] == \
            player_num[1] + 1 and player_num[1] == player_num[0] + 1:
        player_result.append(5)
        player_result.append(player_num[2])
    elif player_hua_se[0] == player_hua_se[1] and player_hua_se[1] == player_hua_se[2]:
        player_result.append(4)
        player_result.append(player_num[2])
    elif player_num[2] == player_num[1] + 1 and player_num[1] == player_num[0] + 1:
        player_result.append(3)
        player_result.append(player_num[2])
    elif player_num[0] == player_num[1] or player_num[1] == player_num[2]:
        player_result.append(2)
        player_result.append(player_num[2])
        player_result.append(player_num[1])
        player_result.append(player_num[0])
    else:
        player_result.append(1)
        player_result.append(player_num[2])
        player_result.append(player_num[1])
        player_result.append(player_num[0])
    return(player_result)
while 'q'!=input('按Q键退出,其他键开始发牌'):
    deal() # 调用发牌函数
    player1_result=judge_player_card(player1) # 调用判断牌型函数
    player2_result=judge_player_card(player2)
    player3_result=judge_player_card(player3)
    player4_result=judge_player_card(player4)
    player5_result=judge_player_card(player5)
    print('玩家1的牌是：',player1,'\t','牌型是：',player1_result)
    print('玩家2的牌是：',player2,'\t','牌型是：',player2_result)
    print('玩家3的牌是：',player3,'\t','牌型是：',player3_result)
    print('玩家4的牌是：',player4,'\t','牌型是：',player4_result)
    print('玩家5的牌是：',player5,'\t','牌型是：',player5_result)









        

