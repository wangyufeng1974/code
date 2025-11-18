# -*- coding: utf-8 -*-
"""
Created on Tue Jan 28 23:24:27 2025

@author: Administrator
"""

import pandas as pd
import os

# 将工作目录设置一下
os.chdir(r"D:\HuaweiMoveData\Users\Administrator\Desktop\实例\常见模块\Pandas")
df=pd.read_csv("3/用户表.csv",engine="python")

# print(df)
# 取身份证号，转换为日期型数据
df['生日']=df['card_num'].str.slice(6,14).astype('M8[ns]')
df['年龄']=pd.to_datetime('2024-12-31')-df['生日']
df['年龄_年']=df['年龄'].astype('m8[Y]')
df['年龄_月']=df['年龄'].astype('m8[M]')
df['年龄_日']=df['年龄'].astype('m8[D]')
print(df)