# -*- coding: utf-8 -*-

import pandas as pd
df=pd.read_csv("商品销售情况表有日期.csv",encoding = 'gbk')
print(df.dtypes)
df.销售日期=df.销售日期.astype("M8[ns]")  # 将销售日期转换为日期时间型
print(df.dtypes)
print(df)
df.单价=df.单价.str.strip("?")  # 将单价列中的？问号去掉
print(df)
df.销售金额=df.销售金额.str.strip("?")  # 
print(df)
print(df.dtypes)

df.单价=df.单价.str.replace(",","")  # 去掉单价列中的，逗号
df.销售金额=df.销售金额.str.replace(",","")  
print(df.dtypes) 
print(df)
df.单价=df.单价.astype(float)  # 将单价列转换为浮点型
df.销售金额=df.销售金额.astype(float)  # 将销售金额列转换为浮点型
print(df)
print(df.dtypes)

df['年']=df.销售日期.dt.year  # 将销售日期中的年拆分出来，形成新列年
df['月']=df.销售日期.dt.month  # 将销售日期中的月拆分出来，形成新列月
df['日']=df.销售日期.dt.day  # 将销售日期中的日拆分出来，形成新列日

print(df)
print(df.dtypes)
