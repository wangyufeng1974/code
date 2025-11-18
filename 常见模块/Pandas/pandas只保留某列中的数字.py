import pandas as pd

df=pd.read_csv("商品销售情况表.txt",encoding = "gbk",sep="\t")
df['新列']=df['月份'].str.extract('(\d+)', expand=False)
print(df)
df.to_excel("123.xlsx",index = False)