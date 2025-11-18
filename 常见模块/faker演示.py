from faker import Faker
fake=Faker('zh-cn')  # faker方法的实例化
name_list=[]
for i in range(100):
    name=fake.name()
    name_list.append(name)
print(name_list)