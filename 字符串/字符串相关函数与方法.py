demo_str = "    hello world!\n"

print(len(demo_str))  # len(demo_str)函数返回字符串demo_str的长度

print(demo_str.strip())  # strip()方法返回demo_str去除两端空白字符之后的字符串
print(demo_str.lstrip())  # lstrip()方法返回demo_str去除左端空白字符之后的字符串
print(demo_str.rstrip())  # rstrip()方法返回demo_str去除右端空白字符之后的字符串

hi = "hello world"
print(hi.split())  # split()的功能是将一个字符串分隔成几个字符串，不写参数，默认使用空格
print(hi.split("l"))  # 使用“l”分隔

hi = hi.replace('hello', 'greet')  # replace()的功能是用逗号后面的字符串替换前面的字符串
print(hi)

print('hao123'.islower())  # islower()判断字符串是否全为小写字母，忽略非字母字符
print('HAO123'.isupper())  # isupper()判断字符串是否全为小写字母，忽略非字母字符
print('HAO123'.isdigit())  # isdigit()判断字符串是否全为数字
print('1234123'.isdigit())  # isdigit()判断字符串是否全为数字

print('hao123'.rjust(20))     # rjust()的功能是字符串按照给定的位数右对齐，空白的地方默认用空格补齐
print('hao123'.rjust(20, "#"))
print('hao123'.ljust(20))     # rjust()的功能是字符串按照给定的位数左对齐，空白的地方默认用空格补齐
print('hao123'.ljust(20, "#"))
print('hao123'.center(20))     # rjust()的功能是字符串按照给定的位数右对齐，空白的地方默认用空格补齐
print('hao123'.center(20, "#"))

print('how are you'.startswith('h'))  # startswith()判断字符串是否以某个字符串开头
print('how are you'.startswith('how'))
print('how are you'.endswith('you'))  # endswith()判断字符串是否以某个字符串结尾

symbol = "*"
str1 = "I love"
str2 = "python"
print(" ".join([str1, str2]))  # 注意括号里面构造了一个列表，因为参数要求是一个可迭代对象
print(symbol.join(str2))  # 括号里是一个字符串，最后返回的是用symbol变量连接这个字符串的各个字符p*y*t*h*o*n

my_str = "I love python"
find_str = "a"
print(my_str.find(find_str))  # find函数返回子串第一次出现的索引位置，起始位置和终止位置默认为字符串的开头和结尾,如果没找到，返回-1
print(my_str.count('o'))

