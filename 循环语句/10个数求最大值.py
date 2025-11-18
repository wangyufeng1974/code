max=0  # 给max变量赋初值
for i in range(1,11):
    number=eval(input(f"请输入第{i}个数："))
    if number>max:  # 如果输入的数比max大，那么把这个数赋值给max
        max=number
print(f"最大值是：{max}")