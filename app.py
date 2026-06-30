from flask import Flask, jsonify, request

app = Flask(__name__)

# Repositorio tempora de datos 
# Esto no representa persistencia de datos 

libros = {
    101:{
        "id": 101, "titulo": "Clean Code", "autor":"Robert C Martin", "disponible":True},
    102:{
        "id": 102, "titulo": "Python crash code", "autor":"Eric Mathers", "disponible":True},
    103:{
        "id": 103, "titulo": "Architecture Patterns", "autor":"GoF", "disponible":False}
}

@app.get("/")
def inicio():
    return jsonify(
        {
            "mesaje": "API REST de Biblioteca Universitaria ",
            "version":"1.0",
            "endpoints": [
                "GET / Libros" #muestra todos los libros
                "GET / libros/ <id>",#informa de un libro
                "Post/ libros", #crea un nuevo libro
                "PUT / libros", #Modifica un libro
                "DELETE / libro/<id>" #Borra un libro

            ]
        }
    )

if __name__ == "__main__":
    app.run(debug=True) 