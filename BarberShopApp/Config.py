import secrets, os

class Config:
    SECRET_KEY = secrets.token_hex(16)
    DATABASE_HOST = os.environ.get('DATABASE_HOST', 'dc303.dawsoncollege.qc.ca')
    DATABASE_NAME = os.environ.get('DATABASE_NAME', 'prj_grp2_ng')
    DATABASE_USER = '2337363'
    DATABASE_PASSWORD = 'AdeleMigz2006!'
    DATABASE_PORT = int(os.environ.get('DATABASE_PORT', 5432))


    
