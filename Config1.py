import os
from dotenv import load_dotenv

load_dotenv()
API_TOKEN = os.getenv('API_TOKEN')
database_user = os.environ.get('database_user')
database_passwotd = os.environ.get('database_passwotd')
database_host = os.environ.get('database_host')
database_name = os.environ.get('database_name')

db_config = {
    'user': database_user,
    'password': database_passwotd,
    'host': database_host,
    'database': database_name
}

db_server_config = {
    'user': database_user,
    'password': database_passwotd,
    'host': database_host
}
