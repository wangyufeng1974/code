# -*- coding: gbk -*-
"""
Created on Sat Dec 21 17:44:28 2024

@author: Administrator
"""

import pandas as pd
df=pd.read_csv("商品销售情况表.csv")
print(df)
d_1=df[df.销售部门=='小组一']
print(d_1)