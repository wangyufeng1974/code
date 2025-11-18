file = open('a1.txt', 'w')  # 注意：以w模式打开文件，写入内容会覆盖原内容，如需要保留原有内容，则使用a模式打开
str = 'Python'
# file.write(str)
str1 = 'Python\n'
file.write(str1)
file.close()