from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return "Home page" 

@app.route("/student/<name>/<int:id>")
def student(name,id):
    return f"Hello  {name} {id}"

if __name__ =="__main__":
    app.run(debug=True)