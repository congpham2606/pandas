import pandas as pd
data={
    'calories':[420,380,390],
    'duration':[50,40,45]
}
df=pd.DataFrame(data)
print(df)
'''Locate Row'''
print(df.loc[0])
print(df.loc[[0,1]])  #lấy hàng 0 và 1
'''đặt tên index'''
df1=pd.DataFrame(data,index=['day1','day2','day3'])
print(df1)
'''locate named indexes'''
print(df1.loc['day2'])
