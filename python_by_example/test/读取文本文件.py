# 1、read方法 通过文件对象的read方法读取文件内容，默认会将所有内容读取出来
fobj = open("hello.txt", "r", encoding="utf-8")  # 创建文件对象encoding="utf-8",设置编码,正常显示中文
# data = fobj.read()  # 调用文件对象的read方法，读出文本文件的内容，赋给data
# print(data)

# 2、readline方法，从文件指针开始只读一行，遇到"\n结束读取，不往下继续读"
# print(fobj.readline())
# print(type(fobj.readline()))

# 3、readlines方法，将文件中的每一行读出来，存成列表的一项，返回列表
for line in fobj.readlines():
    print(line, end="")  # print输出默认结尾加换行，这样会多一个空行，所以设置以空字符串结尾

# 4、循环遍历的方法
for line in fobj:
    print(line, end="")
