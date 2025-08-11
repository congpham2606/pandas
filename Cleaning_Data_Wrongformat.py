'''chuyện đổi từ định dạng sai sang định dạng chính xác'''
import pandas as pd
df=pd.read_csv('fitness_data.csv')
print(df)
df['Date']=pd.to_datetime(df['Date'], format='mixed')
print(df)
'''xóa hàng'''
df.dropna(subset=['Date'], inplace= True) #xóa hàng có ô trống ở cột date
print(df)
