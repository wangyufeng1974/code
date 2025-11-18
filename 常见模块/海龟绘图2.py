import turtle as t
import time

t.screensize(800, 600, 'green')  # 设置绘画窗口800乘以600，画布颜色绿色
tp = t.Pen()
tp.ht()  # 隐藏海龟
tp.color('red')  # t.color可以有两个参数，第一个指定轮廓色，第二个指定填充色，如果只有一个参数，默认轮廓和填充都是这个颜色
tp.begin_fill()  # 开始填充，填充色由t.color的参数给出
tp.circle(100)
tp.end_fill()
time.sleep(5)
t.clearscreen()
t.mainloop()