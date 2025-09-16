from flask import Flask, render_template, url_for, request, redirect
from flask_sqlalchemy import SQLAlchemy
from flask_session import Session
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user

app = Flask(__name__)
#app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///books.db' #creates database
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SESSION_TYPE'] = 'sqlalchemy'
app.config['SECRET_KEY'] = 'your-secret-key'

db = SQLAlchemy(app)
app.config['SESSION_SQLALCHEMY'] = db
Session(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login' #Redirect if not authenticated

#create db model
class Books(db.Model):
    book_id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100),nullable=False)
    author = db.Column(db.String(100),nullable=False)

    def __repr__(self):
        return super().__repr__()

#create db for user login, UserMixin provides methods for authentication
class Users(UserMixin, db.Model):
    login_id = db.Column(db.Integer,primary_key=True)
    username = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(100),nullable=False)

    def __repr__(self):
        return super().__repr__()
    
     

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/login", methods=["POST", "GET"])
def login():
    if request.method == "POST":
        username = request.form['username','password']
        password = request.form['password']
        return redirect(url_for("user",usr=user))
    return render_template("login.html")

@app.route("/<usr>")
def user(usr):
    return f"<h1>{usr}</h1>"


if __name__ == "__main__":
    app.run(debug=True)
