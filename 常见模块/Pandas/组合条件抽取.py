# -*- coding: utf-8 -*-
"""
Created on Mon Jan 13 10:04:43 2025

@author: Administrator
"""

import pandas as pd
df=pd.read_csv("商品销售情况表有日期.csv",engine='python',encoding='gbk')
# print(df)
df.销售日期=pd.to_datetime(df.销售日期)
a=df[(df.销售部门.str.contains("小组一|小组二")) & (df.月份.str.contains("1月份|2月份")) & (df.销售数量>100)] 
print(a)