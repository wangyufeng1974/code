n=input('请输入一个数：')
while True:
    if n.isdigit():
        if n==n[::-1]:
            print(f'{n}是回文数');break
        else:
            print(f'{n}不是回文数')
            break
    else:
        n=input("您输入的不是一个数，请重新输入：")

