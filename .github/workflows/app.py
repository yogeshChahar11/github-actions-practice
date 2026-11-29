#this code is from http//flast-app
from flask import Flask, render_template
app = Flask(__name__)


@app.route('/')
def hello_world():
    return render_template('index.html')
    #this will render index.html file


@app.route('/health')
def health():
    return 'Server is up and running perfectly and  thans fine'
