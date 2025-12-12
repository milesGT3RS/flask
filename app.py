from flask import Flask
from typing import Optional
from datetime import datetime, timezone
from random import randint
from flask import render_template, request, redirect
from flask import Flask, request, jsonify
from flask import current_app, send_from_directory
from flask import url_for
from markupsafe import Markup
import os
from flask_sqlalchemy import SQLAlchemy 
from flask_migrate import Migrate
import sqlalchemy.orm as so 
import sqlalchemy as sa
from config import Config
from flask_login import LoginManager
# from models import User

basedir=os.path.abspath(os.path.dirname(__file__)) #stores folder name 

app = Flask(__name__)
app.config.from_object(Config)
app.config['UPLOAD_FOLDER'] = 'uploads'

# two different parts of db itself (db, migrate)
db = SQLAlchemy(app)
migrate = Migrate(app, db)
login = LoginManager(app)
login.login_view = 'login'

from models import User

#file upload/download functionality source: https://medium.com/@mohitdubey_83162/python-building-a-file-upload-and-download-system-with-python-flask-69e19e2c83af
def allowed_file(filename):
    ALLOWED_EXTENSIONS = set(['ips'])
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route ('/upload_file', methods=['POST'])
def upload_file():
    print("Reached file upload")
    if request.method == 'POST':
        #checks to see if file is present
        if 'file' not in request.files:
            return jsonify({'error': 'No file part'})
        
        file = request.file['file']

        #checks if user has selected a file 
        if file.filename == '':
            return jsonify({'error': 'No file selected'})
        
        if file and allowed_file(file.filename):
            filename = file.filename #secure filename can be implemented here
            print("File is ", filename)

        #create upload dir if it doesn't exist
        if not os.path.exists(app.config['UPLOAD_FOLDER']):
            os.makedirs(app.config['UPLOAD_FOLDER'])
        
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(file_path)

        #call document read function here:
        #ReadDocumentsRAG.read_document(file_path)

        while True:
            try:
                filename = input("Enter name of file: ")
                
                with open (filename, "r+") as f:
                    contents = f.read()
                    break
                
            except FileNotFoundError:
                print("file has to be in same folder as this and end .txt")

        return jsonify({'success': 'File Uploaded'})
    else:
        return jsonify({'error': 'Invalid file format'})
    
# Downloading files in flask
@app.route("/download/<path:filename>", methods=["GET"])
def download(filename):
    downloads = os.path.join(current_app.root_path, "downloadable")
    print(downloads + "/" + filename)
    return send_from_directory(downloads, filename)

@login.user_loader
def load_user(id):
    return db.session.get(User, int(id))

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///" + os.path.join(basedir, "app.db") #configureing name of db file

#db = SQLAlchemy(app)
#migrate = Migrate(app, db)

class Accounts(db.Model):
    first_name:so.Mapped[str] = so.mapped_column(sa.String(64),primary_key = True) #index=True optimizes for search
    last_name:so.Mapped[str] = so.mapped_column(sa.String(64)) #index=True optimizes for search
    email:so.Mapped[str] = so.mapped_column(sa.String(120), index=True,
                                             unique=True)
    password:so.Mapped[Optional[str]] = so.mapped_column(sa.String(256))

    def __init__(self):
        pass

class Tests(db.Model):
    test_ID:so.Mapped[str] = so.mapped_column(sa.String(64),primary_key = True) #index=True optimizes for search
    file:so.Mapped[str] = so.mapped_column(sa.String(64)) #index=True optimizes for search
    out_File:so.Mapped[str] = so.mapped_column(sa.String(120), index=True,
                                             unique=True)
    user:so.Mapped[int] = so.mapped_column(sa.ForeignKey(User.id), index=True) #index=True optimizes for search
    # user_last:so.Mapped[str] = so.mapped_column(sa.ForeignKey(Accounts.last_name),
                                            #    index=True) #index=True optimizes for search
    description:so.Mapped[str] =  so.mapped_column(index=True, default="A default description")
    timestamp: so.Mapped[datetime] = so.mapped_column(
        index=True, default=lambda: datetime.now(timezone.utc))

    def __init__(self):
        pass

class Log(db.Model):
    log_ID:so.Mapped[str] = so.mapped_column(primary_key = True) #index=True optimizes for search
    user:so.Mapped[int] = so.mapped_column(sa.ForeignKey(User.id)) #index=True optimizes for search
    timestamp:so.Mapped[datetime] = so.mapped_column(index=True, default=lambda: datetime.now(timezone.utc))
    description:so.Mapped[str] =  so.mapped_column(index=True, default="A default description")


    def __init__(self):
        pass

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/login')
def login():
    return 'Login'

@app.route('/account')
def account():
    return 'The account page'

@app.route("/account", methods=["GET", "POST"])
def sumbitAccounts_form():
    query = sa.select(Accounts)
    d = db.session.scalars(query).all()
    if request.method == 'POST':
        # form_data = request.form

        pass
    elif request.method == 'POST':
        # do post stuff, like store form field data
        print(f"Form submitted with name {request.form["name"]}")
        obj = Accounts()
        obj.description = request.form["description"]
        db.session.add(obj)

        pass
    db.session.commit # commit changes at the end of the route
    return render_template('account.html', accounts=d)            

@app.route('/test/')
def projects_test():
    return 'The test page'

@app.route('/projects/')
def projects():
    return 'The project page'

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