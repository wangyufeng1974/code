import pandas as pd

df=pd.read_excel("商品销售情况表.xlsx")
print(df)
print(df.dtypes)  # dataframe.dtype,df所有列的数据类型
print(df.销售数量.dtype)  # series.dtype,dataframe.列名.dtype,某列数据类型

df.销售数量=df.销售数量.astype(str)  # 将销售数量转为字符串型
print(df.销售数量.dtype)