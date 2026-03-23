import pandas as pd 

def transform_to_DataFrame(data):
    df = pd.DataFrame(data)
    return df


def transform_data(data, exchange_rate):
    data['Price_in_pounds'] = data['Price'].replace('£', '', regex=True).astype(float)

    rating_mapping = {
        'One' : 1,
        'Two' : 2,
        'Three' : 3,
        'Four' : 4,
        'Five' : 5,
    }
    data['Price_in_rupiah'] = (data['Price_in_pounds'] * exchange_rate).astype(int)


    data = data.drop(columns=['Price'])


    data['Title'] = data['Title'].astype('string')
    data['Availability'] = data['Availability'].astype('string')

    return data

