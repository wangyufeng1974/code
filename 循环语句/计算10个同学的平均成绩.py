score=[]
for i in range(10):
       cheng_ji=eval(input("请输入成绩："))
       score.append(cheng_ji)
sum=sum(score)
average=sum/10
max=max(score)
min=min(score)
print("最高分：",max)
print("最低分：",min)
print("平均分",average)