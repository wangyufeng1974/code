from random import *

lst = ['a', 'b', 'aa', 4, 5, 6, 'abc']

print(random())
print(random())

print(randint(1, 10))
print(randint(1, 10))

print(randrange(1, 11, 2))
print(randrange(1, 11, 2))

print(choice(lst))

shuffle(lst)
print(lst)

