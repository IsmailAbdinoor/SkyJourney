from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy import text
from flask_login import LoginManager
from dotenv import load_dotenv
import os

load_dotenv()

db=SQLAlchemy()
login_manager=LoginManager()

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY']=os.environ["SECRET_KEY"]
    app.config['SQLALCHEMY_DATABASE_URI']=os.environ["DATABASE_URI"]

    from .model import User
    db.init_app(app)
    with app.app_context():
        try:
            db.session.execute(text("SELECT DATABASE()"))
            db.create_all()
            print("database connected")
        except SQLAlchemyError as e:
            print(f"database not initialized {e}")
            raise

    from .auth import auth
    from .views import views

    app.register_blueprint(views,url_prefix='/')
    app.register_blueprint(auth,url_prefix='/')

    
    login_manager.init_app(app)
    login_manager.login_view='auth.login'

    @login_manager.user_loader
    def user_loader(id):
        return db.session.get(User,int(id))

    return app
