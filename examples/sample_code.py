# Sample Flask application for testing

from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/user/<name>')
def user(name):
    return f"Hello {name}"

@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = "admin123"  # Hardcoded password - security issue!
    return f"Welcome {username}"

def divide(a, b):
    return a / b  # No division by zero check!

# Unused variable
unused_var = 42