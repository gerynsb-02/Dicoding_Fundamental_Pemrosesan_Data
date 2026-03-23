import pandas as pd 
import numpy as np 

parquet_file_path = 'data_test.parquet'

num_rows = 10**8


data = {
    "user_id" : np.arange(num_rows),
    "value" : np.random.randint(-10000, 10001, size=num_rows)
}

df = pd.DataFrame(data)

df.to_parquet(parquet_file_path, index=False, row_group_size = 5*10**6)

print('Data parquet berhasil dibuat!')