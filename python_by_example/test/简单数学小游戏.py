from random import randint, choice


def add(x, y):
    return x + y


def sub(x, y):
    return x - y


def exam():
    cmds = {"+": add, "-": sub}  # 将加法运算和减法运算的函数名与运算符号定义成字典
    nums = [randint(1, 100) for i in range(2)]  # 从1-99的数中，随机取出一个，使用for 实现执行两次
    nums.sort(reverse=True)  # 将列表降序排列
    op = choice("+-")
    result = cmds[op](*nums)  # 从字典中取出运算符号对应的键值组成函数，使用*nums表示从nums列表取出两个元素
    prompt = f"{nums[0]}{op}{nums[1]}="
    tries = 0
    while tries < 3:
        try:
            answer = int(input(prompt))
        except:
            continue
        if answer == result:
            print("Very good")
            break
        print("Wrong answer.")
        tries += 1
    else:
        print(prompt, result)


def main():
    while True:
        exam()
        try:
            yn = input("Continue(y/n)?").strip()[0]
        except IndexError:
            continue
        except (KeyboardInterrupt, EOFError):
            print()
            yn = "n"
        if yn in "nN":
            break


if __name__ == "__main__":
    main()
