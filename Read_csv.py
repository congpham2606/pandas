'''Read CSV Files'''
import pandas as pd
df=pd.read_csv('data.csv')
print(df.to_string()) #hàm to_string để liệt kê hết các hàng ra
print(df)
'''max rows'''
print(pd.options.display.max_rows) #kiểm tra số hàng max nó có thể trả về hết
