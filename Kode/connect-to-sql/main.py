from sqlalchemy import create_engine, Table, Column, Integer, String, MetaData, insert

# ✅ connection string (STRING, bukan engine)
DATABASE_URL = 'mysql+pymysql://root:dean@localhost:3306/companydb'

engine = create_engine(DATABASE_URL)

metadata = MetaData()

user_table = Table(
    "users",
    metadata,
    Column("id", Integer, primary_key=True, autoincrement=True),
    Column("first_name", String(50)),
    Column("last_name", String(50))
)

# buat tabel
metadata.create_all(engine)

data_user = [
    {"first_name": "Evans", "last_name": "Sudarsono"},
    {"first_name": "John", "last_name": "Sutiyoso"},
    {"first_name": "Indah", "last_name": "Cahya"}
]

with engine.connect() as connection:
    try:
        print('Terhubung dengan basis data')

        insert_statement = insert(user_table)
        connection.execute(insert_statement, data_user)

        connection.commit()
        print("Data berhasil ditambahkan!")

    except Exception as e:
        print(f"Terjadi kesalahan: {e}")