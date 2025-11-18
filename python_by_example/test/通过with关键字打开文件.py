# 文件操作有三个步骤，打开，读写，关闭。如果使用with关键字打开文件，则可以省去一步，当with语句结束时，文件自动关闭
with open("hello.txt") as fobj:
    print(fobj.readline())
# print(fobj.readline())  # with语句结束，文件关闭，在使用readline会收到异常
