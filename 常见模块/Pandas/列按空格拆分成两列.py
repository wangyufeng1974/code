# -*- coding: utf-8 -*-
"""
Created on Fri Dec 20 17:57:08 2024

@author: Administrator
"""

# -*- coding: utf-8 -*-

import pandas as pd
df=pd.read_csv("商品销售情况表有日期.csv",encoding = 'gbk')
print(df.dtypes)

df[['品牌','型号']]=df.商品名称.str.split(expand=True)  # 注意两层方括号
print(df)