with open('test.txt') as file:  # 注意文件的编码
    while True:
        line=file.readline()
        if line:
            print(line)
        else:
            break
