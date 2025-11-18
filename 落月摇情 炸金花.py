# coding='gbk'
from random import shuffle  # shuffle函数能够使得列表随机排列顺序，可以模拟洗牌

suit = ['♦', '♣', '♥', '♠']  # 四种花色
num = [2, 3, 4, 5, 6, 7, 8, 9, 10, 'J', 'Q', 'K', 'A']  # 十三种点数
poker = []  # 定义存放一副扑克的空列表
player_name_list = []  # 定义存放玩家名字的列表
player_card_list = {}  # 定义存放玩家三张牌的字典，key为玩家名字，value为他的三张牌列表
player_card_result = {}  # 定义 存放玩家最终牌型的字典，key为玩家名字，value为根据他的牌型计算出的大小值
player_card_style = []  # 定义存放美味玩家牌型的列表


def input_player_name(p_name_list):  # 定义输入玩家名字函数，返回玩家名字list
    i = 1
    while True:
        name = input(f'请输入第{i}位玩家的名字 ：')
        if len(name) != 0:  # 容错处理
            p_name_list.append(name)
            i += 1
            if i > 5:
                break
        else:
            continue
    return p_name_list


def generate_poker():  # 生成扑克牌52张函数
    for i in suit:
        for j in num:
            poker.append([i, j])
    return (poker)


def deal(poke, p_name_list):  # 定义发牌函数，返回每位玩家的三张牌
    shuffle(poke)  # 洗牌
    player1_cards = []
    player2_cards = []
    player3_cards = []
    player4_cards = []
    player5_cards = []
    p_card_list = {}
    for n in range(0, 15, 5):  # 模拟发牌过程，将牌堆的牌顺序发给五位玩家
        player1_cards.append(poke[n])
        player2_cards.append(poke[n + 1])
        player3_cards.append(poke[n + 2])
        player4_cards.append(poke[n + 3])
        player5_cards.append(poke[n + 4])
    p_card_list[player_name_list[0]] = player1_cards
    p_card_list[player_name_list[1]] = player2_cards
    p_card_list[player_name_list[2]] = player3_cards
    p_card_list[player_name_list[3]] = player4_cards
    p_card_list[player_name_list[4]] = player5_cards
    return (p_card_list)


def card_style(s, nu):  # 定义牌型大小列表，返回 豹子牌型list 同花牌型list 顺子牌型list 对子牌型 单张牌型，并按大小顺序排好
    same_three = []  # 定义豹子牌型列表
    flush = []  # 定义同花牌型列表
    straight = ['A', 2, 3]  # 定义顺子牌型列表
    double = []  # 定义对子牌型列表
    single = []  # 定义单张牌型列表
    all_three = []
    for k in nu:
        same_three.append([k, k, k])  # 按从小到大的顺序生成豹子牌型列表
    for s1 in range(11):
        straight.append([nu[s1], nu[s1 + 1], nu[s1 + 2]])  # 按从小到大的顺序生成顺子牌型列表
    for f1 in s:
        flush.append([f1, f1, f1])  # 按从小到大的顺序生成同花牌型列表
    for d1 in nu:
        for d2 in nu:
            for d3 in nu:
                if d1 == d2 and d2 == d3:
                    continue
                elif d1 == d2 or d2 == d3:
                    double.append([d1, d2, d3])  # 按从小到大的顺序生成对子牌型列表
    nu1 = list(range(2, 15))
    i = 12
    while i >= 0:
        j = i - 1
        while j >= 0:
            n = j - 1
            while n >= 0:
                all_three.append([num[n], num[j], num[i]])  # 先生成三张牌点数能够生成的所有牌型列表
                n -= 1
            j -= 1
        i -= 1
    all_three.reverse()
    all_three.remove([2, 3, 'A'])  # 除去2，3，A情况
    for a3 in all_three:
        if a3 in straight:
            all_three.remove(a3)  # 移去顺子情况
    single = all_three  # 生成最终单张牌型列表，从小到大排列
    return same_three, flush, straight, double, single  # 返回 五种牌型小到大的list


def card_result(p_card):  # 定义函数处理每位玩家手中的三张牌，返回他的花色列表和点数列表
    p_card_suit = []
    p_card_num = []
    for p_c in p_card:
        p_card_suit.append(p_c[0])
        if p_c[1] == 'J':  # 处理JQKA的情况
            p_c[1] = 11
        elif p_c[1] == 'Q':
            p_c[1] = 12
        elif p_c[1] == "K":
            p_c[1] = 13
        elif p_c[1] == 'A':
            p_c[1] = 14
        p_card_num.append(p_c[1])
    p_card_num.sort(reverse = False)  # 将玩家牌的点数排序处理，以便搜索牌型
    for p_c_n in range(0, len(p_card_num)):  # 处理JQKA的情况
        if p_card_num[p_c_n] == 11:
            p_card_num[p_c_n] = 'J'
        elif p_card_num[p_c_n] == 12:
            p_card_num[p_c_n] = 'Q'
        elif p_card_num[p_c_n] == 13:
            p_card_num[p_c_n] = 'K'
        elif p_card_num[p_c_n] == 14:
            p_card_num[p_c_n] = 'A'
    if p_card_num == [2, 3, 'A']:
        p_card_num = ['A', 2, 3]
    return (p_card_suit, p_card_num)


def display_card(p_card):  # 定义显示玩家手中的牌
    p_c_l = []
    for p_c in p_card:
        p_c_l.append(p_c[0] + str(p_c[1]))
    return p_c_l


# 主程序开始
print('炸金花'.center(50, '-'))
poker = generate_poker()  # 调用函数，生成除大小王之外的一副扑克牌
same_three, flush, straight, double, single = card_style(suit, num)  # 调用函数，得到五种牌型列表
input_player_name(player_name_list)  # 调用函数，得到五位玩家名字列表
while True:
    key_press = input('按"s"键开始发牌：按"q"键退出：').strip().lower()
    if key_press == 's':
        player_card_list = deal(poker, player_name_list)
        key_press1 = input('按"c"键开牌:').strip().lower()
        if key_press1 == 'c':
            for name in player_name_list:
                print(f'玩家 {name} 的牌是：{display_card(player_card_list[name])}')
                player_card_suit, player_card_num = card_result(player_card_list[name])
                if player_card_num in same_three:
                    player_card_result[name] = 6 * 1000 + same_three.index(
                        player_card_num)  # 豹子定义为6，牌型值为6*1000+豹子列表中的index值
                elif player_card_num in flush and player_card_suit in straight:
                    player_card_result[name] = 5 * 1000 + straight.index(
                        player_card_num)  # 同花顺定义为5，牌型值为5*1000+顺子列表中的index值
                elif player_card_suit in flush:
                    player_card_result[name] = 4 * 1000 + flush.index(
                        player_card_suit)  # 同花定义为4，牌型值为4*1000+同花列表中的index值
                elif player_card_num in straight:
                    player_card_result[name] = 3 * 1000 + straight.index(
                        player_card_num)  # 顺子定义为3，牌型值为3*1000+顺子列表中的index值
                elif player_card_num in double:
                    player_card_result[name] = 2 * 1000 + double.index(
                        player_card_num)  # 对子定义为2，牌型值为2*1000+对子列表中的index值
                else:
                    player_card_result[name] = 1 * 1000 + single.index(
                        player_card_num)  # 单张定义为1，牌型值为1*1000+顺子列表中的index值
                player_card_style.append(player_card_result[name])
            for k, v in player_card_result.items():
                if v == max(player_card_style):
                    winner = k
            print(f'恭喜玩家 {winner} :,你赢了!!!')
            print('下一轮'.center(50, '-'))
    elif key_press == 'q':
        exit('感谢使用，再见')
    else:
        continue
