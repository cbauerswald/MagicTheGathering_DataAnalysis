import dotenv
import os
from sqlalchemy import create_engine
import psycopg

dotenv.load_dotenv()
dbms = 'postgresql'
package = 'psycopg'
user = 'postgres'
password = os.getenv('POSTGRES_PASSWORD')
host = 'localhost'
port = '5432'
db = 'seventeen_lands'

def connect_db() -> object:
    engine = create_engine(f"{dbms}+{package}://{user}:{password}@{host}:{port}/{db}")
    return engine  


def make_db() -> object:
    dbserver = psycopg.connect(
        user=dbms, 
        password=password, 
        host=host,
        port=port
    )
    dbserver.autocommit = True
    cursor = dbserver.cursor()
    try:
        cursor.execute(f'CREATE DATABASE {db}')
    except:
        cursor.execute(f'DROP DATABASE {db}')
        cursor.execute(f'CREATE DATABASE {db}')



'''
Check if database exists
'''
# cursor.execute("SELECT datname FROM pg_database")
# databases = cursor.fetchall()
# databases