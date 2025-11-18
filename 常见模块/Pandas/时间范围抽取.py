# -*- coding: utf-8 -*-
"""
Created on Mon Jan 13 09:48:59 2025

@author: Administrator
"""

import pandas as pd

df=pd.read_csv("商品销售情况表有日期.csv",engine='python',encoding='gbk')
# print(df)
df.销售日期=pd.to_datetime(df.销售日期)  # 将销售日期列转换为时间型数据
a=df[df.销售日期>=pd.to_datetime("2024-12-1")]  # 筛选销售日期在2024年12月1日之后的数据
print(a)