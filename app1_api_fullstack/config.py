import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-cambiar-en-produccion'
    
    # Obtener DATABASE_URL
    database_url = os.environ.get('DATABASE_URL')
    
    # Render a veces usa postgres:// en lugar de postgresql://
    # SQLAlchemy necesita postgresql://
    if database_url and database_url.startswith('postgres://'):
        database_url = database_url.replace('postgres://', 'postgresql://', 1)
    
    # Si no hay DATABASE_URL, usar una local por defecto
    SQLALCHEMY_DATABASE_URI = database_url or 'sqlite:///local.db'
    
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Configuración para producción
    SQLALCHEMY_ENGINE_OPTIONS = {
        'pool_pre_ping': True,
        'pool_recycle': 300,
        'pool_size': 10,
        'max_overflow': 20
    }