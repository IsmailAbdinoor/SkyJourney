from flask import Blueprint,render_template,request,flash,redirect,url_for
from werkzeug.security import generate_password_hash,check_password_hash
from flask_login import login_user,login_required,logout_user,current_user
from . import db
from .model import User

auth=Blueprint('auth',__name__)

@auth.route('/login',methods=['POST','GET'])
def login():
    if request.method=="POST":
        email=request.form.get("email")
        password=request.form.get("password")

        user=User.query.filter_by(email=email).first()

        if user:
            if check_password_hash(user.password,password):
                flash("Logged in",category='success') 
                login_user(user,remember=True)
                return redirect(url_for("views.mainPage")) 
            else:
                flash("Incorrect password",category='error')
        else:
            flash("email does not exist",category='error')

    return render_template("login.html")

@auth.route('/logout',methods=['POST'])
@login_required
def logout():
    logout_user()
    return redirect(url_for("auth.login"))

@auth.route("/signup",methods=['GET','POST'])
def signup():
    if request.method =="POST":
        email=request.form.get("email")
        username=request.form.get("username")
        password=request.form.get('password')
        password2=request.form.get("confirm_password")

        user=User.query.filter_by(email=email).first()
        if user:
            flash("User already exists",category="error")
        elif len(username) < 7: 
            flash("username is too short",category='error')
        elif len(password) < 7 or len(password2) < 7:
            flash("password is too short",category='error')
        elif password !=password2:
            flash("passwords don't match",category='error')
        elif len(email) < 7 or "@" not in email:
            flash("email is too short or you are missing an @",category='error')
        else:
            new_user=User(email=email,name=username,password=generate_password_hash(password2))
            db.session.add(new_user)
            db.session.commit()
            login_user(new_user,remember=True)
            flash("SUCCESSFULLY SIGNED UP",category='success')
            return redirect(url_for('views.home'))
            
        

    return render_template("signup.html")
