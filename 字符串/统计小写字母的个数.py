n=0
str='AbcDeFGhIJ'
print('小写字母有',end=":")
for s in str:
    if s.islower():
        print(s,end=",")
        n+=1
print()
print(f'{str}中一共有{n}个小写字母。')