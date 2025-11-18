# -*- coding: utf-8 -*-
"""
Created on Wed Jan 29 00:26:05 2025

@author: Administrator
"""

import pandas as pd,os

os.chdir(r"D:\HuaweiMoveData\Users\Administrator\Desktop\实例\常见模块\Pandas")
df=pd.read_csv("3/登录表.csv",engine="python")

print(df)

df['date']=df.date.astype('M8[ns]')
# py=pd.Timedelta(1,'d')
py=pd.Timedelta(days=1)  # 16行与17行的两种写法都可以
df['date_1']=df['date']-py