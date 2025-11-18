from 常见模块 import pandas筛选数据并导出 as pd

df=pd.read_csv("商品销售情况表.txt",encoding = "gbk",sep="\t")
df_sorted=df.sort_values(by="排名",ascending = False)  # 排序，ascending升序，by 列名
print(df_sorted)
print("-"*200)
print(df_sorted.head(10))
print("-"*200)
df['单价']=df['单价'].str.strip("?")
df['销售金额']=df['销售金额'].str.strip("?")

print(df)