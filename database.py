import psycopg2

def get_connection():
    return psycopg2.connect(
        host='127.0.0.1',
        user='postgres',
        password='20709970',
        port='5432',
        dbname='test_db'
    )