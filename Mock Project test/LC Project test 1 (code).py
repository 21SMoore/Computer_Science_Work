from flask import Flask, render_template, url_for, request
app = Flask(__name__)

@app.route('/')
def home_page():
    return render_template('LC Project test 1.html')

@app.route('/JC')
def about_page():
    return render_template('JCpage.html')

@app.route('/LC')
def forms_test():
    return render_template('LCpage.html')

@app.route('/receive_form_data', methods=['POST'])
def receive_from_data():
    data = request.form#saves dict
    print(request.form)#prints dict
    return 'Apple'

if __name__ == '__main__':
    app.run()