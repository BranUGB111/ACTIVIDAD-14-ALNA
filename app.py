from flask import Flask, render_template, request, jsonify
from chatbot import generar_respuesta

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/mensaje/", methods=["POST"], strict_slashes=False)
def procesar_mensaje():

    datos = request.get_json()

    if not datos:
        return jsonify({
            "respuesta": "No se recibieron datos."
        })

    mensaje = datos.get("mensaje", "").strip()

    if mensaje == "":
        return jsonify({
            "respuesta": "Por favor escribe una pregunta."
        })

    respuesta = generar_respuesta(mensaje)

    return jsonify({
        "respuesta": respuesta
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)