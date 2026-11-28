from flask import Flask, render_template, request

app = Flask(__name__)

PRECIO_TARRO = 9000

USUARIOS = {
    "juan": {"clave": "admin", "mensaje": "Bienvenido administrador juan"},
    "pepe": {"clave": "user", "mensaje": "Bienvenido usuario pepe"},
}


def formato_pesos(valor):
    """Devuelve el valor como $12.345 (puntos como separador de miles)."""
    return f"${valor:,}".replace(",", ".")


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    resultado = None
    error = None

    if request.method == "POST":
        try:
            nombre = request.form["nombre"].strip()
            edad = int(request.form["edad"])
            tarros = int(request.form["tarros"])

            if not nombre or edad < 0 or tarros < 0:
                raise ValueError

            total_sin_descuento = tarros * PRECIO_TARRO

            if edad > 30:
                porcentaje = 25
            elif edad >= 18:
                porcentaje = 15
            else:
                porcentaje = 0

            total_a_pagar = total_sin_descuento * (100 - porcentaje) // 100

            resultado = {
                "nombre": nombre,
                "porcentaje": porcentaje,
                "total_sin_descuento": formato_pesos(total_sin_descuento),
                "total_a_pagar": formato_pesos(total_a_pagar),
            }
        except ValueError:
            error = "Ingresa un nombre y valores numéricos válidos (sin negativos)."

    return render_template("ejercicio1.html", resultado=resultado, error=error)


@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    mensaje = None
    error = None

    if request.method == "POST":
        usuario = request.form["usuario"].strip()
        clave = request.form["clave"]

        datos = USUARIOS.get(usuario)
        if datos and datos["clave"] == clave:
            mensaje = datos["mensaje"]
        else:
            error = "Usuario o contraseña incorrectos."

    return render_template("ejercicio2.html", mensaje=mensaje, error=error)


if __name__ == "__main__":
    app.run(debug=True)