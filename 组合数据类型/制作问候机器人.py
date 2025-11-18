bot_dict = {
    "你好": "你好呀！",
    "谢谢": "不客气！",
    "再见": "拜拜",
}
response = ""

while True:
    command = input("py_bot>")
    for message in bot_dict:
        if message in command:
            response = bot_dict[message]
            break

    if response == "":
        response = "对不起，我不知道你在说什么"
    print(response)

    if "再见" in command:
        break
