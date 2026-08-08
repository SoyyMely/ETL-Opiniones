"""
Genera un dataset simulado de comentarios de clientes, como si vinieran
de una fuente externa 

Usa los clientes y productos reales del proyecto (data/clients.csv y
data/products.csv) para que los IDs sean consistentes con el resto
del sistema
"""

import os
import random

import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")

PLATAFORMAS = ["App Móvil", "WhatsApp Business", "Chat de Soporte", "Google Play", "App Store"]
FUENTE = "API"

COMENTARIOS_POSITIVOS = [
    "Excelente producto, superó mis expectativas.",
    "Muy buena calidad, llegó a tiempo.",
    "Lo recomiendo totalmente, volveré a comprar.",
    "Atención al cliente impecable.",
    "Relación calidad-precio muy buena.",
]

COMENTARIOS_NEGATIVOS = [
    "El producto llegó dañado, muy decepcionante.",
    "No cumple con lo que anuncian, no lo recomiendo.",
    "Tardó demasiado en llegar.",
    "Mala calidad, se dañó a los pocos días.",
    "El soporte técnico no resolvió mi problema.",
]

COMENTARIOS_NEUTROS = [
    "El producto cumple, nada extraordinario.",
    "Está bien, pero esperaba un poco más.",
    "Cumple su función básica.",
    "Ni bueno ni malo, promedio.",
]

TODOS_LOS_COMENTARIOS = COMENTARIOS_POSITIVOS + COMENTARIOS_NEGATIVOS + COMENTARIOS_NEUTROS


def _fecha_aleatoria():
    mes = random.randint(1, 12)
    dia = random.randint(1, 28)
    return f"2025-{mes:02d}-{dia:02d}"


def generar_comentarios(cantidad=60, semilla=42):
    
    random.seed(semilla)

    clientes = pd.read_csv(os.path.join(DATA_DIR, "clients.csv"))
    productos = pd.read_csv(os.path.join(DATA_DIR, "products.csv"))

    comentarios = []
    for i in range(1, cantidad + 1):
        cliente = clientes.sample(1).iloc[0]
        producto = productos.sample(1).iloc[0]

        comentarios.append(
            {
                "id": f"API-{i:04d}",
                "cliente": cliente["Nombre"],
                "id_cliente": int(cliente["IdCliente"]),
                "producto": producto["Nombre"],
                "id_producto": int(producto["IdProducto"]),
                "comentario": random.choice(TODOS_LOS_COMENTARIOS),
                "fecha": _fecha_aleatoria(),
                "plataforma": random.choice(PLATAFORMAS),
                "fuente": FUENTE,
            }
        )

    return comentarios


# Dataset generado una sola vez al iniciar el servidor
COMENTARIOS = generar_comentarios()