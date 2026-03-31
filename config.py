import os
from sqlalchemy import create_engine

class Config(object):
    SECRET_KEY = "ClaveSecreta"
    SESSION_COOKIE_SECURE = False  # Cambiar a True en producción


class DevelopmentConfig(Config):
    DEBUG = True

    SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://root:meliodas23%23@127.0.0.1/taqueria'
    SQLALCHEMY_TRACK_MODIFICATIONS = False