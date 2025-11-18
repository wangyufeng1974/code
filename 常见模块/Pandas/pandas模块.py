import pandas as pd

df=pd.read_csv("商品销售情况表.csv")  # pandas模块导入csv文件read_csv,数据结构为dataframe,赋值给名为df的对象
# print(df)
print(df[0:2])  # 输出df的前两行，即0与1行
# print(df[2])  # 输出df索引为2的行
print(df.iloc[0:2])  # 输出df的前两行，iloc[0:2]即0与1行
print(df.head(2))  # head(2)输出前两行
print(df.tail(3))  # tail(3)后三行
print(df.iloc[2])  # 输出df索引为2的行
print(df["月份"])  # 输出df的“月份”列,方括号为切片操作符
print(df.月份)  # 输出df的"月份"列
print(df[["月份","排名"]])  # 外层的[为列表，内层的为切片操作符


