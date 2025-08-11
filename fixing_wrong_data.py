import pandas as pd
df=pd.read_csv('fitness_data.csv')
print(df)
df.loc[7,'Duration']=45 # thay hàng 7 cột duration =45
print(df)
for x in df.index:
    if df.loc[x,'Duration']>120:
        df.loc[x,'Duration']=120 
for x in df.index:
    if df.loc[x,'Maxpulse']>150:
        df.drop(x,inplace=True)
print(df)