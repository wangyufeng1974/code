for n in range(100,1000):
    sum=0
    for i in str(n):
        sum=sum+int(i)**3
    if sum==n:
        print(n)
