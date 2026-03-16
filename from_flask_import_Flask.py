from flask import Flask
import random 


app = Flask(__name__)

@app.route("/")
def inicio():
    return "<h1> Bienvenido a mi pagina web </h1>" \
    "p> Escribe una pregunta en la barra de direcciones asi: /pregunta/Sere_un_hacker <p>" \

if __name__ == "__main__":
    app.run(debug=True)