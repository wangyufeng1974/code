filename = input('请输入新建的文件名：')
with open(filename, 'w+') as file:
    file.write('This is a test!')
    file.seek(10)
    con = file.read(4)
    print(con)