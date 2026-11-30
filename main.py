from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def menu():
    return render_template("index.html")


@app.route("/ejercicio01", methods=["GET", "POST"])
def ejercicio01():
    resultado = None

    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        edad = int(request.form.get("edad"))
        cantidad = int(request.form.get("cantidad"))

        precio_tarros = 9000
        total_sin_descuento = cantidad * precio_tarros

        if 18 <= edad <= 30:
            porcentaje_descuento = 0.15
        elif edad > 30:
            porcentaje_descuento = 0.25
        else:
            porcentaje_descuento = 0

        descuento = total_sin_descuento * porcentaje_descuento
        total_pagar = total_sin_descuento - descuento

        resultado = {
            "nombre": nombre,
            "total_sin_descuento": total_sin_descuento,
            "descuento": descuento,
            "porcentaje_descuento": int(porcentaje_descuento * 100),
            "total_pagar": total_pagar
        }

    return render_template("ejercicio01.html", resultado=resultado)


@app.route("/ejercicio02", methods=["GET", "POST"])
def ejercicio02():
    mensaje = None

    if request.method == "POST":
        usuario = request.form.get("usuario", "").strip()
        contrasena = request.form.get("contrasena", "")

        if usuario == "juan" and contrasena == "admin":
            mensaje = "Bienvenido Administrador juan"
        elif usuario == "pepe" and contrasena == "user":
            mensaje = "Bienvenido Usuario pepe"
        else:
            mensaje = "Usuario o contraseña incorrectos"

    return render_template("ejercicio02.html", mensaje=mensaje)


if __name__ == "__main__":
    app.run(debug=True)