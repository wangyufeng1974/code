with open("file_tell_seek.txt", 'r') as file:
    pos1 = file.tell()
    print(pos1)
    a = file.read(7)
    print(a)
    print(file.tell())
    b = file.read(5)
    print(b)
    print(file.tell())
