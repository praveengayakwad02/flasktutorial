from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return "Home page" 

@app.route("/about")
def about():
    return "About us"

@app.route("/contact")
def contact():
    return "Contact us"

@app.route("/users")
def users():
    return "static user"

@app.route("/user/<name>")
def user(name):
    return f"Hello  {name}"

@app.route("/student/<name>/<course>")
def student(name,course):
    return f"Hello  {name} {course}"



if __name__ =="__main__":
    app.run(debug=True)