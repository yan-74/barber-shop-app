import secrets, os

class Config:
    SECRET_KEY = secrets.token_hex(16)
    DATABASE_HOST = os.environ.get('DATABASE_HOST', 'dc303.dawsoncollege.qc.ca')
    DATABASE_NAME = os.environ.get('DATABASE_NAME', 'prj_grp2_ng')

    DATABASE_USER = os.environ.get('DATABASE_USER', '2336720') #CHANGE
    DATABASE_PASSWORD = os.environ.get('DATABASE_PASSWORD', 'Yellowlion001!') #CHANGE

    DATABASE_PORT = int(os.environ.get('DATABASE_PORT', 5432))


    
