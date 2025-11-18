#偶数
a=1
sum_a=0
while a<=100:
    if a % 2 == 0:
        sum_a=sum_a+a
    a=a+1
#奇数
sum_i=0
for i in range(1,100,2):
    sum_i=sum_i+i

print(sum_i-sum_a)
