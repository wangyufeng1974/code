try:
    num = int(input("Number:"))
    result = 100 / num
except (ValueError, ZeroDivisionError) as e:
    print("无效输入", e)
except (KeyboardInterrupt, EOFError) as e:
    print("\nBye-Bye", e)
else:
    print(result)
    print("Done")
   