import secrets, os

class Config:
    SECRET_KEY = secrets.token_hex(16)
    DATABASE_HOST = os.environ.get('DATABASE_HOST', 'localhost')
    DATABASE_NAME = os.environ.get('DATABASE_NAME', 'postgres')

    DATABASE_USER = "postgres"
    DATABASE_PASSWORD = "Adele2006"

    DATABASE_PORT = int(os.environ.get('DATABASE_PORT', 5432))


    
