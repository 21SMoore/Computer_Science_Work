#use flask to be our server and send/recieve data from website
from flask import Flask, render_template, url_for, request
app = Flask(__name__)

@app.route('/')
def home_page():
    return render_template('index.html')

if __name__ == "__main__":
    app.run()