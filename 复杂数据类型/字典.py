student1 = {"name": "张三", "age": 18, "gender": "男"}   # 定义学生信息字典
contacts = {"张三": "03132112300", "李四": "01085559008", "王五": "02232120910"}  # 定义学生姓名与电话号码的字典

print(student1["name"])  # 输出student1字典中name键对应的值
print(contacts["张三"])   # 输出contacts字典中张三键对应的值
print("张三" in student1)  # 输出student1中是否有张三这个键
print("name" in student1)  # 输出student1中是否有name这个键

student1["id"] = "1011"  # 先检查student1中是否有id这个键，如果有，则使用新的值覆盖旧的值，如果没有，则将键值对添加到字典中
print(student1)
student1["name"] = "李四"  # 由于student1中存在name键，所以新的值会覆盖旧的值
print(student1)

student1.pop("name")  # pop方法的功能是，删除student1字典中name键对应的键值对
print(student1)

del student1["age"]  # 删除age键，对应的键值对
print(student1)

student1.clear()  # 清除student1中所有的键值对
print(student1)

for name in contacts:  # 遍历contacts中所有的键
    print(name)

for phone in contacts.values():  # 遍历contacts中所有的值
    print(phone)

for name, phone in contacts.items():  # 遍历contacts中所有的键和值
    print(name, phone,sep=":")

print(contacts.get("张三", "不存在"))  # 输出 contacts中张三对应的值，如果没有张三这个键，则返回不存在
print(contacts.get("赵六", "不存在"))


