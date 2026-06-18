from sqlalchemy import create_engine

# GANTI password kalau beda
engine = create_engine ("postgresql+psycopg2://postgres:postgres@localhost:5432/e-commerce_db")

def load_to_db(df, table_name):
    df.to_sql(table_name, engine, if_exists="append", index=False)
    print(f"Loaded to {table_name}")