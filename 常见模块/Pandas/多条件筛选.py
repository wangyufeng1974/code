# -*- coding: utf-8 -*-
"""
Created on Sat Dec 21 18:00:38 2024

@author: Administrator
"""

# -*- coding: gbk -*-
"""
Created on Sat Dec 21 17:44:28 2024

@author: Administrator
"""

import pandas as pd
df=pd.read_csv("商品销售情况表.csv")
print(df)
d_1_2=df[df.销售部门.isin(['小组一','小组二'])]  # 注意isin为方法，后面加括号
print(d_1_2)