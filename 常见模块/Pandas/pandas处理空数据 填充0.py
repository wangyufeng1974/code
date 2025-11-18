import pandas as pd
# import numpy as np

df=pd.read_csv("商品销售情况表 含空.txt",encoding = "gbk",sep="\t")

# print(df)

df.奖励=df.奖励.fillna(0)

df.to_csv("商品销售表填0.csv")

