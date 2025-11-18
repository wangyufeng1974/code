name_list = []
while True:
    name = input('请输入您的姓名：')
    if name.lower() == 'q':
        break
    name_list.append(name)
print(name_list)
