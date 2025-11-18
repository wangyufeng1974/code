name_set1 = {"赵", "钱", "孙", "李"}
name_set2 = {"赵", "钱", "孙", "李", "周"}
name_set3 = {"周", "吴", "郑", "王"}
name_set4 = name_set1.union(name_set3)
name_set5 = name_set2.intersection(name_set3)
name_set6 = name_set2.difference(name_set1)

print(name_set1.issubset(name_set2))
print(name_set3.issubset(name_set1))
print(name_set4)
print(name_set5)
print(name_set6)



