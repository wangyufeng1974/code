# -*- coding: utf-8 -*-
"""
Created on Fri Jan 31 11:17:24 2025

@author: Administrator
"""

import pandas as pd,os

os.chdir(r"D:\HuaweiMoveData\Users\Administrator\Desktop\实例\常见模块\Pandas")

df=pd.read_csv("3/商品表.csv",engine='python')

yuzhi=[0,30,50,100,1000]

df['价格段']=pd.cut(df['price'], yuzhi)
# 区间数据形式的分组标签不方便阅读，可以设置参数labels自定义标签列表
biaoqian=['0-30元','30-50元','50-100元','100-1000元']
df['价格段']=pd.cut(df['price'],yuzhi,labels=biaoqian)