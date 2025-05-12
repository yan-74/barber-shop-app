import secrets, os

class Config:
    SECRET_KEY = secrets.token_hex(16)
    DATABASE_HOST = os.environ.get('DATABASE_HOST', 'dc303.dawsoncollege.qc.ca')
    DATABASE_NAME = os.environ.get('DATABASE_NAME', 'prj_grp2_ng')

    DATABASE_USER = os.environ.get('DATABASE_USER')
    DATABASE_PASSWORD = os.environ.get('DATABASE_PASSWORD')

    DATABASE_PORT = int(os.environ.get('DATABASE_PORT', 5432))

    JWT_SECRET_KEY = secrets.token_hex(32)