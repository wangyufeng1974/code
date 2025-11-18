from faker import Faker
fake = Faker('zh-cn')
name = [fake.name() for i in range(101)]
print(name)