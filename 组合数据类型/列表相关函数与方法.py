list1 = [1, 2, 3, 4, 5, 6, 7, 8]
list2 = ['banana', 'orange', 'apple', 'watermelon', 'apple', 'pear']
list4 = [3, 5, 1, 2, 4, 7, 6]

print(len(list1), len(list2))
print(max(list1))
print(min(list1))
print(max(list2))
print(min(list2))

list1.append(20)
print(list1)

print(list2.count('apple'))

list1.extend(list2)
print(list1)

print(list1.index('apple'))
print(list1.index('apple', 12))

list1.insert(5, 30)
print(list1)

list1.pop()
print(list1)

list1.remove('apple')
print(list1)

list2.reverse()
print(list2)

list2.sort()
print(list2)
print(list2.sort())

list5 = sorted(list4)
print(list5)

list1.clear()
print(list1)

list3 = list2.copy()
print(list3)

print(sorted(list5 + list2))

