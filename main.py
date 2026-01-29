from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    with open('src/home.html', 'r', encoding='utf-8') as f:
        html_content = f.read()
    return html_content, 200, {'Content-Type': 'text/html'}

@app.route('/catalog')
def catalog():
    with open('src/catalog.html', 'r', encoding='utf-8') as f:
        html_content = f.read()
    return html_content, 200, {'Content-Type': 'text/html'}

@app.route('/category')
def category():
    with open('src/category.html', 'r', encoding='utf-8') as f:
        html_content = f.read()
    return html_content, 200, {'Content-Type': 'text/html'}

@app.route('/contacts')
def contacts():
    with open('src/contacts.html', 'r', encoding='utf-8') as f:
        html_content = f.read()
    return html_content, 200, {'Content-Type': 'text/html'}

if __name__ == '__main__':
    app.run(debug=True)