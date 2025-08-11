'''Viewing the Data'''
import pandas as pd
df=pd.read_csv('data.csv')
print(df.head(10))
print(df.head()) # in ra 5 hàng đầu
print(df.tail()) # in ra 5 hàng cuối
'''Info About the Data'''
print(df.info())
