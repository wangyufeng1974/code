import tkinter as tk

window = tk.Tk()

window.title('小飞日记')

window.geometry('450x300')

print('电脑的分辨率是%dx%d'%(window.winfo_screenwidth(),window.winfo_screenheight()))

# 要求窗口的大小，必须先刷新一下屏幕

window.update()

print("窗口的分辨率是%dx%d"%(window.winfo_width(),window.winfo_height()))

# 禁止拉伸窗口

window.resizable(0,0)

# 改变背景颜色

window.config(background="#6fb765")

# 设置窗口置顶

window.attributes("-topmost", True)

# 设置窗口的透明度

window.attributes('-alpha', 0.8)

# 设置窗口被允许调整的最大范围，与resizable()冲突

# window.maxsize(600,600)

# 设置窗口被允许最小调整的范围，与resizable()冲突

# window.minsize(60,60)

# 更改左上角窗口的icon图标

# window.iconbitmap(r'F:\02A业务相关\97A办公小程序\115ico.ico')

# 添加文本内容，并对字体添加相应的格式font（字体，字号，“字体类型”）

text = tk.Label(window, text="小飞日记", bg="yellow", fg="red", font=('Times', 15, 'bold italic underline'))

# 将文本内容放置在窗口内

text.pack()

# 添加按钮，以及按钮的文本，并通过command参数设置关闭窗口的功能
click_btn = tk.PhotoImage(file='aa.png')

button = tk.Button(window, text="关闭", command=window.quit, image = click_btn)

# 将按钮放置在主窗口内

button.pack(side="bottom")

# 进入主循环，显示主窗口

window.mainloop()