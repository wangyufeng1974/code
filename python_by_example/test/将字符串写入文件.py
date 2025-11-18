# write方法 向文件写入字符串，返回写入的字节数
fobj = open("abc.txt", "w+", encoding="utf-8")
print(fobj.write("Hello，world！!"))
