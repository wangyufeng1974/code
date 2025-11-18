a = int(input("请输入你的分数："))
if 0 < a < 60:
    print("不及格")
elif 60 <= a < 70:
    print("及格")
elif 70 <= a < 85:
    print("良好")
elif 85 <= a <= 100:
    print("优秀")
