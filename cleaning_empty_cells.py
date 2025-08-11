import pandas as pd 
df=pd.read_csv('data.csv')
new_df=df.dropna() #xóa hàng có ô trống và không phải ở dataframe gốc
print(new_df.to_string())
df.dropna(inplace=True) # xóa vào dataframe gốc
print(df)
'''thay đổi giá trị ô trống'''
df1=pd.read_csv('data.csv')
df1.fillna(130,inplace=True) # thay các ô trống bằng 130
'''chỉ thay thế cho cột được chỉ định'''
df2=pd.read_csv('data.csv')
df2.fillna({'Calories':130},inplace= True) #chỉ thay thế cột calories 
print(df2.to_string())
'''replace usn Mean,Median, Mode'''
df3=pd.read_csv('data.csv')
x=df3['Calories'].mean() #tính trung bình của cột calories
print(df3.fillna({'Calories':x}))
print(df3)
x1=df3['Calories'].median() #tính trung vị của cột calories
print(df3.fillna({'Calories':x1}))
x2=df3['Calories'].mode()[0] #tính mode và trả về 1 series có 1 value
print(df3.fillna({'Calories':x2}))