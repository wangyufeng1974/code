height = int(input("请输入您的身高："))
weight = int(input("请输入您的体重："))
bmi = weight / (height/100) ** 2
if bmi >= 25:
    print(f'您的体质指数是{bmi}，你有些偏重，需要加强锻炼')
elif bmi >= 18.5:
    print(f'您的体质指数是{bmi}，标准体重，继续保持')
else:
    print(f'您的体质指数是{bmi}，您有些偏瘦，加强营养')