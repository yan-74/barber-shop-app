import secrets, os

class Config:
    SECRET_KEY = secrets.token_hex(16)
    DATABASE_HOST = os.environ.get('DATABASE_HOST', 'localhost')
    DATABASE_NAME = os.environ.get('DATABASE_NAME', 'prj_grp2_ng')
    DATABASE_USER = os.environ.get('DATABASE_USER', 'postgres')
    DATABASE_PASSWORD = os.environ.get('DATABASE_PASSWORD', 'Mariobros2015')
    DATABASE_PORT = int(os.environ.get('DATABASE_PORT', 5432))


    
