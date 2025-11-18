# coding=gbk
import pandas as pd
# import numpy as np

df=pd.read_csv('ÉÌÆ·ÏúÊÛÇé¿ö±í º¬¿Õ.txt',encoding = 'gbk',sep='\t')

# print(df)

df.½±Àø=df.½±Àø.fillna(df.½±Àø.mean(skipna=False).round(1))

df.to_csv('ÉÌÆ·ÏúÊÛ±íÌîÆ½¾ùÖµ.csv')
