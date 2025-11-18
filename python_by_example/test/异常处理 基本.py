try:
    num=int(input("Number:"))
    result=100/num
    print(result)
    print("Done")
except ValueError:
    print("无效输入")
except ZeroDivisionError:
    print("无效输入")
except KeyboardInterrupt:
    print("\nBye-Bye")
except EOFError:
    print("\nBye-Bye")
