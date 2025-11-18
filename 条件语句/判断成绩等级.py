# 输入成绩，输出等级
score = int(input('请输入成绩：'))

if score < 60:
    print("不及格")
elif score < 70:
    print('及格')
elif score < 85:
    print('良好')
else:
    print('优秀')
