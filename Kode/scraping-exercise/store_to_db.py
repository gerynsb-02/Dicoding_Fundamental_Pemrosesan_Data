from sqlalchemy import create_engine

def store_to_postgre(data, db_url):
    try:
        engine = create_engine(db_url)

        with engine.connect() as con:
            data.to_sql('bookstoscrape', con=con, if_exist='append', index=False)
            print('Data berhasil ditambahkan!')

    
    except Exception as e:
        print(f"Terjadi kesalahan saat menyimpan data: {e}")