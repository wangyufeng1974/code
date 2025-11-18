for i in range(1,101):
    for j in range(1,101):
        for k in range(1,101):
            if i+j+k==100 and 5*i+3*j+k/3==100:
                print(f'公鸡有{i}只，母鸡有{j}只，小鸡有{k}只。')
