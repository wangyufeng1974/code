# -*- coding: utf-8 -*-
"""
Created on Sun Jan 26 11:19:51 2025

@author: Administrator
"""

import pandas as pd

df=pd.read_csv("3/开明出版社.csv",engine="python")
df['书名&作者']=df['item_name']+'&'+df['author']
print(df)