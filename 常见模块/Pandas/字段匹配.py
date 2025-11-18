# -*- coding: utf-8 -*-
"""
Created on Mon Jan 27 16:42:17 2025

@author: Administrator
"""

import pandas as pd

df1=pd.read_csv("3/登录表.csv",engine="python")
df2=pd.read_csv("3/用户表.csv",engine="python")

df=pd.merge(df1, df2,how="inner",on="uid")
print(df)

df3=pd.merge(df1, df2,how="left",left_on=['uid','date'],right_on=['uid','reg_date'])
print(df3)