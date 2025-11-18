# -*- coding: utf-8 -*-
"""
Created on Sat Jan  4 09:41:21 2025

@author: Administrator
"""

import pandas as pd
df=pd.read_csv("商品销售情况表.csv")
# print(df)
d_huawei_xiaomi=df[df.商品名称.str.contains("HUAWEI|小米")]
print(d_huawei_xiaomi)