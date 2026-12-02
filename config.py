import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'jai-hind-ki-sena-secret-key-2026-courage-honor')
    
    # Database mode: 'auto' (tries MySQL, falls back to SQLite), 'mysql', or 'sqlite'
    DB_MODE = os.environ.get('DB_MODE', 'auto')
    
    # MySQL Database Configuration
    MYSQL_HOST = os.environ.get('MYSQL_HOST', 'localhost')
    MYSQL_PORT = int(os.environ.get('MYSQL_PORT', 3306))
    MYSQL_USER = os.environ.get('MYSQL_USER', 'root')
    MYSQL_PASSWORD = os.environ.get('MYSQL_PASSWORD', '')
    MYSQL_DB = os.environ.get('MYSQL_DB', 'jai_hind_ki_sena')
    
    # SQLite Database Configuration (fallback & standalone mode)
    SQLITE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jai_hind_ki_sena.db')
    
    # Application details
    APP_NAME = "Digital Indian Defence Information System"
    APP_TAGLINE = "The Ultimate Defence Aspirants & Engineering Cadet Portal"
    VERSION = "2.0.0"
