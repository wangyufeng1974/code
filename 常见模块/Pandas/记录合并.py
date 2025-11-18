# -*- coding: utf-8 -*-
"""
Created on Mon Jan 13 12:40:55 2025

@author: Administrator
"""

import pandas as pd

df1=pd.read_csv("3/译林出版社.csv",engine="python")
df2=pd.read_csv("3/开明出版社.csv",engine="python")
df3=pd.read_csv("3/作家出版社.csv",engine="python")

df_all=pd.concat([df1,df2,df3],ignore_index="True")