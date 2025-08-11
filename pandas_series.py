import pandas as pd
'''series'''
a=[1,2,3]
myvar=pd.Series(a)
print(myvar)
'''labels'''
print(myvar[0])
'''Create Labels'''
a1=[1,7,2]
myvar1=pd.Series(a1,index=['x','y','z'])
print(myvar1)
print(myvar1['x'])
'''key/value objects as Series'''
calories={'day1':420,'day2':380,'day3':390}
myvar2=pd.Series(calories)
print(myvar2)
'''DataFrames'''
data={
    'calories':[420,380,390],
    'duration':[50,40,45]
}
myvar3=pd.DataFrame(data)
print(myvar3)