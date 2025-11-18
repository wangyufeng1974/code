'''
有100张写着1到100的牌，按顺序排列，最开始所有牌都背面朝上放置。
某人从第二张牌开始，隔1张牌翻牌，然后第2,4,6，...，100张牌就会变成正面朝上
接下来，另一个人从第3张牌，隔2张牌翻牌，再接下来又有一个人从第4张牌开始，隔3张牌翻牌
像这样，从第n张牌开始，每隔n-1张牌翻牌，直到没有可翻动的牌为止
求当所有牌不再变动时，所有背面朝上的牌的数字
'''

num_dict = {}
for i in range(1, 101):
    num_dict[i] = False
    # print(num_dict[i])
for i in range(2, 101):
    for j in range(i, 101, i):
        # if i % j == 0:
        #     # print(num_dict[i])
        num_dict[j] = not num_dict[j]
for i in range(1, 101):
    if not num_dict[i]:
        print(i)