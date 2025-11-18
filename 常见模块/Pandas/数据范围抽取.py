# -*- coding: utf-8 -*-
"""
Created on Sat Jan  4 10:30:04 2025

@author: Administrator
"""

import pandas as pd
df=pd.read_csv("商品销售情况表.csv")
print(df[df.销售数量>100])