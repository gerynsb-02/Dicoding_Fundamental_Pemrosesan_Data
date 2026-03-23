import pandas as pd

df1 = pd.DataFrame({
    'id': [1, 2, 3],
    'name' : ['Alice', 'Bob', 'Charlie']
})

df2 = pd.DataFrame({
    'id' : [1, 3, 4],
    'age':[25, 30, 22]
})

print(df1)
print('____')
print(df2)

# Menggabungkan data menggunakan inner join
result = pd.merge(df1, df2, on='id', how='inner')
print(result)

# Menggabungkan data menggunakan left join 
result = pd.merge(df1, df2, on='id', how='left')
print(result)

# Menggabungkan data menggunakan right join
result = pd.merge(df1, df2, on='id', how='right')
print(result)

# Menggabungkan data menggunakan outer join 
result = pd.merge(df1, df2, on='id', how='outer')
print(result)