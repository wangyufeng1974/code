user_name = input('请输入用户名：')
password = input('请输入密码：')
if user_name == 'admin' and password == '12345678':
    print(f'欢迎登录，{user_name}')
else:
    print('用户名或密码错误！')
