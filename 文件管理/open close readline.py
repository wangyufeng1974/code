file = open('test.txt', encoding = 'utf-8')
while True:
    line = file.readline()
    if line:
        print(line)
    else:
        break
file.close()