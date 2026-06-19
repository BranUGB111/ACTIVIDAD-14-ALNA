import json
import random
from datetime import datetime


def cargar_intenciones():
    with open("intents.json", encoding="utf-8") as archivo:
        return json.load(archivo)


INTENCIONES = cargar_intenciones()


def responder_hora():
    return datetime.now().strftime(
        "Son las %H:%M horas."
    )


def responder_fecha():
    return datetime.now().strftime(
        "Hoy es %d/%m/%Y."
    )


def buscar_en_intenciones(texto):

    for intent in INTENCIONES["intents"]:

        coincidencias = intent["patterns"]

        if any(
            patron.lower() in texto
            for patron in coincidencias
        ):
            return random.choice(
                intent["responses"]
            )

    return None


def generar_respuesta(mensaje):

    mensaje = mensaje.lower().strip()

    # 1. Primero buscamos en intents.json para que respete frases como "horario" o "buenos dias"
    respuesta = buscar_en_intenciones(mensaje)
    if respuesta:
        return respuesta

    # 2. Si no hubo coincidencias en intents.json, entonces evaluamos las palabras clave sueltas
    if "hora" in mensaje:
        return responder_hora()

    if "fecha" in mensaje or "dia" in mensaje:
        return responder_fecha()

    if "temperatura" in mensaje:
        return (
            "La temperatura aproximada en Tepic "
            "es de 30°C."
        )

    # 3. Respuesta por defecto si no entró en ninguna de las anteriores
    return (
        "Lo siento, no encontré una respuesta "
        "para esa consulta."
    )