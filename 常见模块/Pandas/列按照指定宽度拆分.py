# -*- coding: gbk -*-
"""
Created on Fri Dec 20 18:13:21 2024

@author: Administrator
"""

import pandas as pd

df=pd.read_csv("商品销售情况表有日期.csv",encoding='gbk')
print(df)
print(df.dtypes)
df['年']=df.销售日期.str.slice(0,4)
print(df)