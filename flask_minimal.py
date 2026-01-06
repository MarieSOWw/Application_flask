# importation des bibliothèques
from flask import Flask

# création de application 
app = Flask(__name__)

#definition des routes
@app.route("/")
def home():
    return "Bienvenue sur flask"

@app.route("/page2")
def page():
    return "pages2"

if __name__ =="__main__":
    app.run(debug=True)