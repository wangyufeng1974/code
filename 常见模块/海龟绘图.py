import turtle
import time

t = turtle.Pen()


for i in ['red', 'blue', 'green', 'orange', 'pink']:
    t.color(i)  # color(color) 设置画笔颜色，参数为r，g，b或颜色名称单位为0-1的百分数
    t.begin_fill()
    for j in range(5):
        t.forward(200)  # forward backward left right 前后（距离）左右（转向角度）
        t.right(144)
    t.up()  # up把笔提起来，离开画布
    t.forward(20)
    t.right(90)
    t.forward(20)
    t.left(90)
    t.down()  # down把笔落下，放在画布上
    t.end_fill()


time.sleep(5)
t.clear()  # 清除屏幕，海龟停留在原位
# print(t.pos())  # pos()返回海龟坐标
time.sleep(5)