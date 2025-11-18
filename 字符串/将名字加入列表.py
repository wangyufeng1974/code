name_list=[]  # 给名字列表赋初值为空
while True:
    name=input("请输入你的名字：按字母q退出").strip()  # strip（）方法作用是：将输入的名字的两端空白字符去掉
    if name.lower()=='q':   # 如果用户输入的是q或Q，则退出循环，lower（）方法是将.前面的字符串转换成小写字母
        break
    else:
        name_list.append(name)  # 将name追加到name_list列表中
print(name_list)