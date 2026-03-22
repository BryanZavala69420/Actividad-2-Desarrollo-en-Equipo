import requests
# URL De la AP
CocoDelTF2 = "http://127.0.0.1:5000/productos"

def Listar_productos():
    try:
        response = requests.get(CocoDelTF2)

        if response.status_code == 200:
            productos = response.json()

            if not productos:
                print("No hay productos registrados.")
                return

            print("\n Lista de productos:")
            for p in productos:
                print(f"Producto: {p['Nombre']} - Precio: ${p['Precio']}")
        else:
            print(f"Error al obtener productos: {response.status_code}")

    except requests.exceptions.ConnectionError:
        print("No se pudo conectar al servidor. ¿Está encendido Flask?")


#aqui se crean los productos 
def Crear_Producto(Nombre, Precio):



    try:
        Datos = {
            "Nombre": Nombre,
            "Precio": Precio
        }
        
        Respuesta = requests.post(CocoDelTF2, json=Datos)

        if Respuesta.status_code == 201:
            print("Se inserto el producto")
        
        elif Respuesta.status_code == 400:
            print("Error, llamen a Dios", Respuesta.json().get("error"))

        else:
           
           
            print(f"Error inesperado: {Respuesta.status_code}")
    except requests.exceptions.ConnectionError:
        print("No se pudo conectar al server")

#Ya aqui se prueba el frontend, por favor asi sea ;;

if __name__ == "__main__":
    Contador = int(input("¿Cuantos productos quiere agregar? "))

    for i in range(Contador):
        Nombre = input("Inserte el producto: ")
        Precio = int(input("Ingrese el precio del producto: "))

        Crear_Producto(Nombre, Precio)


    Listar_productos()