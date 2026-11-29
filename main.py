from flask import Flask, render_template, request

app = Flask(__name__)
PRECIO_TARRO = 9000
USUARIOS = {
    "juan": ("admin", "administrador"),
    "pepe": ("user", "usuario"),
}


def calcular_compra(edad, cantidad):
    porcentaje = 0
    if edad > 30:
        porcentaje = 25
    elif edad >= 18:
        porcentaje = 15

    subtotal = cantidad * PRECIO_TARRO
    descuento = subtotal * porcentaje // 100
    return subtotal, descuento, subtotal - descuento


def verificar_usuario(nombre, contrasena):
    usuario = USUARIOS.get(nombre)
    if usuario and usuario[0] == contrasena:
        return f"Bienvenido {usuario[1]} {nombre}"
    return "Usuario o contraseña incorrectos"


@app.route("/")
def inicio():
    return render_template("index.html")


@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    nombre = request.form.get("nombre", "").strip()
    edad = request.form.get("edad", "")
    cantidad = request.form.get("cantidad", "")
    compra = None
    mensaje = None

    if request.method == "POST":
        try:
            edad_numero = int(edad)
            cantidad_numero = int(cantidad)
            if not nombre or edad_numero < 0 or cantidad_numero < 1:
                raise ValueError
            compra = calcular_compra(edad_numero, cantidad_numero)
        except ValueError:
            mensaje = "Ingresa un nombre, una edad válida y al menos un tarro."

    return render_template(
        "ejercicio1.html", nombre=nombre, edad=edad, cantidad=cantidad,
        compra=compra, mensaje=mensaje,
    )


@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    nombre = request.form.get("nombre", "")
    mensaje = None
    if request.method == "POST":
        mensaje = verificar_usuario(nombre, request.form.get("contrasena", ""))

    return render_template(
        "ejercicio2.html", nombre=nombre, mensaje=mensaje, compra=None,
    )


if __name__ == "__main__":
    app.run()
