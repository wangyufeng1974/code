import datetime

now=datetime.datetime.now()
today=datetime.datetime.today()
date=now.date()
time=now.time()
print(today)
print(now)
print(date)
print(time)

print(now.strftime('%y-%m-%d'))  # 注意字母Y和字母y意义是不同的
print(now.strptime('24-6-18 10:37:55','%y-%m-%d %H:%M:%S'))
