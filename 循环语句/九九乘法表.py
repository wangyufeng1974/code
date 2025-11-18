for i in range(1,10):
    for j in range(1,i+1):
        if i==j:
            print(f'{j}*{i}={j * i}')
        else:
            print(f'{j}*{i}={j * i}', end = ' ')
