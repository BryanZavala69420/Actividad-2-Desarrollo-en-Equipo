#importacion de Flask
from flask import Flask, request, jsonify

#aplicacion de FLASK
app = Flask(__name__)
#base de datos en memoria
Lista_Productos = []
Contador_Id=1

#Aqui van las ruta, creo
@app.route("/")
def hello_world():
    return "<p>Hello, Worlssssd!</p>"

@app.route('/productos', methods=['GET', 'POST'])
def productos():
    global Contador_Id

    if request.method == 'GET':
        return jsonify(Lista_Productos), 200
    
    if request.method == 'POST':
        Datos = request.get_json()

        Nombre = Datos.get('Nombre')
        Precio = Datos.get('Precio')

        #aqui se verifica el precio, creo
        if Precio is None or Precio <=0:
            return jsonify({"error": "El precio debe ser mayor a cero!!"}), 400

        #aqui se crea un nuevo producto ¿Puedo usar una base de datos? No me gusta como el codigo se va viendo, se ve feo...

        Producto_Nuevo ={
            "Id": Contador_Id,
            "Nombre": Nombre,
            "Precio": Precio
        }

        Lista_Productos.append(Producto_Nuevo)
        Contador_Id += 1

        return jsonify(Producto_Nuevo), 201




    





