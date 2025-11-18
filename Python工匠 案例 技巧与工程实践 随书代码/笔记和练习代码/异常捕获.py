def incr_by_one(value):
    """对输入整数加1，返回新的值
    :param value: 整型，或者可以转成整型的字符串
    :return: 整型结果
    """
    try:
        return int(value) + 1
    except(TypeError, ValueError) as e:  # 将错误信息存储在e中
        print(f'Unable to perform incr for value:"{value}",error:{e}')


if __name__ == '__main__':
    print(incr_by_one('8a'))
