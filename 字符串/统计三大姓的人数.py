from faker import Faker  # 从faker库中，导入Faker对象，faker库是第三方库，在编程序之前，需要在终端状态使用pip install faker安装一下

fake=Faker('zh_cn')  # Faker实例化，zh_cn表示使用简体中文生成
name_list=[fake.name() for _ in range(100)]
# print(name_list)

num_wang=num_zhang=num_li=0  # 给存放三大姓人数的变量赋初值为0
for name in name_list:
    if name.startswith("张"):
        num_zhang+=1
    elif name.startswith("王"):
        num_wang+=1
    elif name.startswith("李"):
        num_li+=1

print(f"姓王的有{num_wang}人。")
print(f"姓李的有{num_li}人。")
print(f"姓张的有{num_zhang}人。")