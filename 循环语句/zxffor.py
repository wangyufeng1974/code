sum=0
for a in range(1,101):
    if a%2==1:
        sum+=a
    else:
        sum=sum+(-a)
print(sum)