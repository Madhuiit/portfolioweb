from flask import Flask,render_template

app = Flask(__name__)
projects_data = [
    {"name": "Project 1", "description": "A simple Hello World app built with Flask."},
    {"name": "Project 2", "description": "This portfolio site itself!"},
    {"name": "Project 3", "description": "An upcoming todo list app."}
]
@app.route('/')
def home():
    return render_template('index.html')
@app.route('/about')
def about():
    return render_template('about.html')
@app.route('/contact')
def contact():
    return render_template('contact.html')
@app.route('/projects')
def projects():
    return render_template('projects.html',projects=projects_data)


if __name__ == '__main__':
    app.run(debug=True)




