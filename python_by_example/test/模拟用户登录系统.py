import getpass

user_db = {}


def register():
    username = input("username:")
    if username in user_db:
        print(f'{username} already exists.')
    else:
        password = input("password:")
        user_db[username] = password


def login():
    username = input("username:")
    password = getpass.getpass(prompt="password:")  # 不显示密码
    print(password)
    if user_db.get(username) != password:
        print("login failed")
    else:
        print("login successful")


def show_menu():
    prompt = """
    (0) register
    (1) login
    (2) exit
    Please input your choice(0/1/2):
    """
    while True:
        cmds = {'0': register , '1': login}  # 将函数存入字典
        choice = input(prompt).strip()
        if choice not in ['0' , '1' , '2']:
            print('Invalid input.Try again.')
            continue
        if choice == '2':
            break
        cmds[choice]()  # 从字典中取出函数，进行调用


if __name__ == '__main__':
    show_menu()
