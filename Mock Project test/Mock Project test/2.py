from flask import Flask, render_template, url_for, request
app = Flask(__name__)

@app.route('/')
def home_page():
    return render_template('LC Project test 1.html')

if __name__ == "__main__":
    app.run()