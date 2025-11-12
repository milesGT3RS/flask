from flask import Flask
from random import randint
from flask import render_template, request, redirect
from flask import url_for
from markupsafe import Markup
import os
from flask_sqlalchemy import SQLAlchemy 
from flask_migrate import Migrate
import sqlalchemy.orm as so 
import sqlalchemy as sa
from config import Config
from flask_login import LoginManager
from models import User

basedir=os.path.abspath(os.path.dirname(__file__)) #stores folder name 

app = Flask(__name__)
app.config.from_object(Config)
# two different parts of db itself (db, migrate)
db = SQLAlchemy(app)
migrate = Migrate(app, db)
login = LoginManager(app)
login.login_view = 'login'

#from app import routes, models

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///" + os.path.join(basedir, "app.db") #configureing name of db file

#db = SQLAlchemy(app)
#migrate = Migrate(app, db)

class Material(db.Model):
    name:so.Mapped[str] = so.mapped_column(primary_key = True) #index=True optimizes for search
    cost:so.Mapped[float] = so.mapped_column(index=True, default=0.00)
    description:so.Mapped[str] = so.mapped_column(default="string of somesort")
    quantity:so.Mapped[int] = so.mapped_column(default=0)

    def __init__(self):
        pass

@app.route('/')
def home():
    return render_template('home.html')
#data display endpoit
@app.route("/materials", methods=["GET", "POST"])
def view_materials():
    query = sa.select(Material)
    d = db.seesion.scalars(query).all()
    if request.method == 'GET':
        # do GET stuff
        pass
    elif request.method == 'POST':
        # do post stuff, like store form field data
        print(f"Form submitted with name {request.form["name"]}")
        obj = Material()
        obj.description = request.form["description"]
        db.session.add(obj)

        pass
    db.session.commit # commit changes at the end of the route
    return render_template('view-materials.html', materials=d)


#from app import routes, models
'''
@app.route('/login')
def login():
    return 'Login'

@app.route('/user/<username>')
def profile(username):
    return f'{username}\'s profile'

with app.test_request_context():
    print(url_for('home'))
    print(url_for('login'))
    print(url_for('login', next='/'))
    print(url_for('profile', username='John Doe'))

@app.get('/login')
def login_get():
    return show_the_login_form()

@app.post('/login')
def login_post():
    return do_the_login()

#url_for('static', filename='style.css')

@app.route('/')
def home():
    return render_template("base.html")

@app.route("/submit-material", methods=["POST"])
def submit():
    first_name =request.form["first_name"]
    print(first_name)
    return "form submitted"

@app.route('/projects/')
def projects():
    return 'The project page'

@app.route('/about')
def about():
    return "<p>Something about info</p>"

@app.route('/hello/')
@app.route('/hello/<name>')
def hello(name=None):
    return render_template('hello.html', person=name)

Markup('<strong>Hello %s!</strong>') % '<blink>hacker</blink>'
Markup.escape('<blink>hacker</blink>')
Markup('<em>Marked up</em> &raquo; HTML').striptags()
'''


'''
str(randint(1,30))
<h1>Hey!</h1>
<p>What's up?>
<button>Click</botton>
html scaping
variable rules
url building
'''