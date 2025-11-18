a=1
b=1
n=int(input('您要计算第几个月的兔子数量？'))
for i in range(1,n-1):
    a,b=b,a+b
print(f'第{n}个月有{b}对兔子。')