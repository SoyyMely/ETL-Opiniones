"""
API REST — fuente externa de comentarios de clientes.

Endpoint principal:
    GET /comentarios  -> lista de opiniones (id, cliente, producto,
                          comentario, fecha, plataforma, fuente)

Endpoints opcionales:
    GET /clientes
    GET /productos
    GET /opiniones     -> alias de /comentarios

"""

import os
import sys

from flask import Flask, jsonify, request

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from api.comentarios_data import COMENTARIOS
from utils.logger import get_logger

import pandas as pd

logger = get_logger("api_server")

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")


@app.route("/", methods=["GET"])
def health_check():
    return jsonify({"status": "ok", "servicio": "API de Opiniones de Clientes"})


@app.route("/comentarios", methods=["GET"])
def get_comentarios():
    """
    Endpoint principal exigido por la especificación.
    """
    resultado = COMENTARIOS

    plataforma = request.args.get("plataforma")
    if plataforma:
        resultado = [c for c in resultado if c["plataforma"].lower() == plataforma.lower()]

    logger.info(f"GET /comentarios | plataforma={plataforma} | devueltos={len(resultado)}")
    return jsonify(resultado)


@app.route("/opiniones", methods=["GET"])
def get_opiniones():
    """Alias de /comentarios, mismo contrato de datos."""
    logger.info(f"GET /opiniones | devueltos={len(COMENTARIOS)}")
    return jsonify(COMENTARIOS)


@app.route("/clientes", methods=["GET"])
def get_clientes():
    clientes = pd.read_csv(os.path.join(DATA_DIR, "clients.csv"))
    logger.info(f"GET /clientes | devueltos={len(clientes)}")
    return jsonify(clientes.to_dict(orient="records"))


@app.route("/productos", methods=["GET"])
def get_productos():
    productos = pd.read_csv(os.path.join(DATA_DIR, "products.csv"))
    logger.info(f"GET /productos | devueltos={len(productos)}")
    return jsonify(productos.to_dict(orient="records"))


@app.errorhandler(404)
def not_found(e):
    return jsonify({"error": "Recurso no encontrado"}), 404


@app.errorhandler(500)
def server_error(e):
    logger.error(f"Error interno del servidor: {e}")
    return jsonify({"error": "Error interno del servidor"}), 500


if __name__ == "__main__":
    logger.info("Iniciando servidor API en http://127.0.0.1:5000")
    app.run(host="127.0.0.1", port=5000, debug=False)