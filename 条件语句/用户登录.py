username = input("请输入您的用户名：")
password = input("请输入您的密码：")

if username=='admin' and password=='12345678':
    print('登录成功！')
elif username != 'admin':
    print('用户名错误')
else:
    print('密码错误')