import os
from datetime import timedelta

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'super-secret-jwt-key-smart-shop-2026')
    JWT_EXPIRATION_DELTA = timedelta(days=7)
    
    # MySQL default connection string with fallback support
    MYSQL_USER = os.environ.get('MYSQL_USER', 'root')
    MYSQL_PASSWORD = os.environ.get('MYSQL_PASSWORD', 'root')
    MYSQL_HOST = os.environ.get('MYSQL_HOST', 'localhost')
    MYSQL_PORT = os.environ.get('MYSQL_PORT', '3306')
    MYSQL_DB = os.environ.get('MYSQL_DB', 'smart_shopping_db')

    # SQLite fallback path
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    SQLITE_DB_PATH = os.path.join(BASE_DIR, 'smart_shopping.db')

    @classmethod
    def get_database_uri(cls):
        # Allow explicit override via DB_URI
        if os.environ.get('DATABASE_URL'):
            return os.environ.get('DATABASE_URL')
        
        # Try MySQL if MYSQL_URL provided or configured, else SQLite for zero-config fallback
        use_mysql = os.environ.get('USE_MYSQL', 'false').lower() == 'true'
        if use_mysql:
            return f"mysql+pymysql://{cls.MYSQL_USER}:{cls.MYSQL_PASSWORD}@{cls.MYSQL_HOST}:{cls.MYSQL_PORT}/{cls.MYSQL_DB}"
        else:
            return f"sqlite:///{cls.SQLITE_DB_PATH}"
