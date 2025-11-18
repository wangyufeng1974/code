def blocks(fobj):
    block = []  # 保存中间结果的列表
    counter = 0
    for line in fobj:
        block.append(line)
        counter += 1
        if counter == 10:
            yield block
            block = []
            counter = 0
        if block:
            yield block


if __name__ == "__main__":
    fobj = open("hello.txt", encoding="utf-8")
    for lines in blocks(fobj):
        print(lines)
        print("#" * 50)
