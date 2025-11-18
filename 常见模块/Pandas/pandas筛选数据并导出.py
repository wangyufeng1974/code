import pandas as pd

df=pd.read_csv("商品销售情况表1.txt",encoding = 'gbk',sep='\t')
# print(df)
df_after=df[df.排名.isnull()]  # 筛选排名为空的记录。存入df_after
df_after.to_csv("11.csv")  # 数据导出
