from flask import Flask
from random import randint
from flask import render_template
from flask import url_for
from flask import request
from markupsafe import Markup

app = Flask(__name__)

#@app.route("/")
#def hW():
#    return "<p>Hello, World!</p>"
#    return render_template('hello.html')

@app.route('/')
def home():
    return render_template("hello.html")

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
str(randint(1,30))
<h1>Hey!</h1>
<p>What's up?>
<button>Click</botton>
html scaping
variable rules
url building
'''