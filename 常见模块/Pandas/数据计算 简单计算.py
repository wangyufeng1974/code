# -*- coding: utf-8 -*-
"""
Created on Tue Jan 28 16:24:58 2025

@author: Administrator
"""

import pandas as pd
df=pd.read_csv("3/商品表.csv",engine='python')
# print(df)
df['打五折']=df['price']*0.5
print(df)