import os

class Config:

    SECRET_KEY = "hospital_2026_super_seguro"

    SQLALCHEMY_DATABASE_URI = "mysql+pymysql://root:@localhost/hospital_db"

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    MAIL_SERVER = "smtp.gmail.com"
    MAIL_PORT = 587
    MAIL_USE_TLS = True

    MAIL_USERNAME = "carlosracines2027@gmail.com"
    MAIL_PASSWORD = "dndw wucc jwdr zsjp"

    UPLOAD_FOLDER = "static/uploads"