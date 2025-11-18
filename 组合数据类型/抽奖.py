import random

name_list = ['陈慧', '王瑜', '王凤英', '胡桂香', '刘建军', '魏龙', '李建', '佘冬梅', '张志强', '刘晨', '刘凤兰', '陈旭', '何玉英', '陈楠', '盛英', '梁淑珍',
             '吉辉', '褚兵', '何秀兰', '叶欣', '宋倩', '桑伟', '颜瑞', '何玉华', '何艳', '杨洁', '陈鹏', '方桂英', '程亮', '孙文', '郭燕', '周建平', '王玉华',
             '李秀荣', '王杨', '刘成', '李晶', '刘建华', '舒秀英', '李飞', '杜玲', '邓辉', '王兰英', '乔洁', '王欣', '段秀兰', '丁琴', '杨玉华', '黄佳', '袁旭',
             '邹琴', '陈柳', '张慧', '黄博', '廖莹', '张阳', '李佳', '黄畅', '时婷婷', '王欣', '陈想', '梁阳', '鞠帅', '孙红', '王凯', '杨芳', '赵晶',
             '邵军', '李楠', '林明', '杨飞', '萧红霞', '夏宇', '严娟', '曾晶', '李辉', '孙秀云', '王建', '游军', '曾洋', '张娟', '黄平', '刘凤英', '鞠桂兰',
             '王浩', '张凯', '苏阳', '李红梅', '朱金凤', '李秀英', '缪文', '杨雷', '欧阳淑珍', '王莹', '宋浩', '孙阳', '李涛', '刘敏', '蒋丽丽', '赵浩']
level3 = []
level2 = []
level1 = []
print('三等奖有：')
for i in range(30):
    name = random.choice(name_list)
    print(name, end = " ")
    level3.append(name)
    name_list.remove(name)

print('\n二等奖有：')
for i in range(6):
    name = random.choice(name_list)
    print(name, end = " ")
    level3.append(name)
    name_list.remove(name)

print('\n一等奖有：')
for i in range(3):
    name = random.choice(name_list)
    print(name, end = " ")
    level3.append(name)
    name_list.remove(name)
