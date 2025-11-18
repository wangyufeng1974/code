num_list=[1,2,3,4,5,6,7]
num_list.append(8)
print(num_list)

print(num_list.count(7))

list2=[9,10]
num_list.extend(list2)
print(num_list)

print(num_list.index(8))

num_list.insert(3,34) # 将2插入到索引为25的位置，当索引大于列表长度时，插入到列表末尾
print(num_list)

num_list.pop()
print(num_list)

num_list.sort(reverse = True)  # reverse=True表示降序排列，默认为False，即升序排列
print(num_list)
