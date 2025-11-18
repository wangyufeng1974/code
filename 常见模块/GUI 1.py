# Tkinter打开一个新窗口
from tkinter import *

windows = Tk()
windows.geometry("300x200")


def b():
    root = Tk()
    root.geometry("200x100")
    Entry(root, text = "这是新的窗口", show = '*').pack()
    root.mainloop()


Button(windows, text = "打开一个新窗口", command = b).pack(pady = 50)
windows.mainloop()
