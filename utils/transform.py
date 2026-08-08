"""
Transformación: homologa las 5 fuentes de opiniones (encuestas,
social, reviews, SQL Server, API) a un esquema común, y luego arma
las dimensiones y la tabla de hechos con el esquema EXACTO del
Data Warehouse real (ver sql/DWHOpiniones.sql):

- Dim_Cliente(IdCliente, NombreCliente, Email, Pais, Edad, TipoCliente)
- Dim_Producto(IdProducto, NombreProducto, NombreCategoria)
- Dim_Fuente(IdFuente, TipoFuente)
- Dim_Plataforma(IdPlataforma, NombrePlataforma)
- Dim_Tiempo(IdTiempo, Fecha, Anio, Trimestre, Mes, NombreMes, Dia, DiaSemana)
- Dim_Sentimiento(IdSentimiento, Clasificacion)
- Fact_Opiniones(IdOpinion, IdCliente, IdProducto, IdFuente, IdPlataforma,
                  IdTiempo, IdSentimiento, Comentario, PuntajeSatisfaccion)
"""

import os

import pandas as pd

from utils.logger import get_logger

logger = get_logger("transform")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")

COLUMNAS_ESTANDAR = [
    "IdOpinionOrigen", "IdCliente", "IdProducto", "TipoFuente",
    "Plataforma", "Fecha", "Comentario", "Clasificacion", "Puntaje",
]

MESES = [
    "Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
    "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre",
]

DIAS_SEMANA = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]

# Catálogo fijo de sentimientos posibles (coincide con los valores reales
# de origen en surveys_part1.csv: Positiva, Negativa, Neutra)
SENTIMIENTOS_BASE = ["Positiva", "Negativa", "Neutra", "No clasificado"]


def unificar_opiniones(csvs, opiniones_db, comentarios_api):
    """
    Recibe el dict de DataFrames de CSV (encuestas, social, reviews),
    el DataFrame de SQL Server y el DataFrame de la API, y devuelve
    un único DataFrame homologado.
    """
    piezas = []

    encuestas = csvs.get("encuestas")
    if encuestas is not None and not encuestas.empty:
        piezas.append(pd.DataFrame({
            "IdOpinionOrigen": encuestas["IdOpinion"].astype(str),
            "IdCliente": encuestas["IdCliente"],
            "IdProducto": encuestas["IdProducto"],
            "TipoFuente": "CSV-Encuestas",
            "Plataforma": "Encuesta",
            "Fecha": encuestas["Fecha"],
            "Comentario": encuestas["Comentario"],
            "Clasificacion": encuestas.get("Clasificación"),
            "Puntaje": encuestas.get("PuntajeSatisfacción"),
        }))

    social = csvs.get("social")
    if social is not None and not social.empty:
        piezas.append(pd.DataFrame({
            "IdOpinionOrigen": social["IdComment"].astype(str),
            # IdCliente/IdProducto vienen como codigos "C019"/"P003";
            # se extrae el numero para que calce con Dim_Cliente/Dim_Producto
            "IdCliente": social["IdCliente"].astype(str).str.extract(r"(\d+)")[0],
            "IdProducto": social["IdProducto"].astype(str).str.extract(r"(\d+)")[0],
            "TipoFuente": "CSV-Social",
            "Plataforma": social["Fuente"],
            "Fecha": social["Fecha"],
            "Comentario": social["Comentario"],
            "Clasificacion": None,
            "Puntaje": None,
        }))

    reviews = csvs.get("reviews")
    if reviews is not None and not reviews.empty:
        piezas.append(pd.DataFrame({
            "IdOpinionOrigen": reviews["IdReview"].astype(str),
            "IdCliente": reviews["IdCliente"],
            "IdProducto": reviews["IdProducto"],
            "TipoFuente": "CSV-Reviews",
            "Plataforma": "Sitio web",
            "Fecha": reviews["Fecha"],
            "Comentario": reviews["Comentario"],
            "Clasificacion": None,
            "Puntaje": reviews["Rating"],
        }))

    if opiniones_db is not None and not opiniones_db.empty:
        piezas.append(pd.DataFrame({
            "IdOpinionOrigen": opiniones_db["id"].astype(str),
            "IdCliente": opiniones_db["IdCliente"],
            "IdProducto": opiniones_db["IdProducto"],
            "TipoFuente": "SQL-Server",
            "Plataforma": "SQL Server",
            "Fecha": opiniones_db["FechaOpinion"],
            "Comentario": opiniones_db["Comentario"],
            "Clasificacion": None,
            "Puntaje": None,
        }))

    if comentarios_api is not None and not comentarios_api.empty:
        piezas.append(pd.DataFrame({
            "IdOpinionOrigen": comentarios_api["id"].astype(str),
            "IdCliente": comentarios_api["id_cliente"],
            "IdProducto": comentarios_api["id_producto"],
            "TipoFuente": "API-Comentarios",
            "Plataforma": comentarios_api["plataforma"],
            "Fecha": comentarios_api["fecha"],
            "Comentario": comentarios_api["comentario"],
            "Clasificacion": None,
            "Puntaje": None,
        }))

    if not piezas:
        logger.warning("No hay datos de ninguna fuente para unificar.")
        return pd.DataFrame(columns=COLUMNAS_ESTANDAR)

    unificado = pd.concat(piezas, ignore_index=True)
    logger.info(f"Opiniones unificadas: {len(unificado)} registros de {len(piezas)} fuente(s).")
    return unificado


def preparar_dimensiones_y_hechos(opiniones):
    """
    A partir del DataFrame unificado, construye:
    - dims: dict con los DataFrames listos para insertar en
      Dim_Fuente, Dim_Plataforma, Dim_Tiempo, Dim_Sentimiento
      (Dim_Cliente y Dim_Producto se cargan aparte, directo desde
      data/clients.csv y data/products.csv).
    - hechos: DataFrame listo para insertar en Fact_Opiniones,
      con IdCliente/IdProducto copiados tal cual (son la misma
      llave que en Dim_Cliente/Dim_Producto).
    Filas sin IdCliente, IdProducto o Fecha válida se descartan
    (la FK correspondiente es NOT NULL en el esquema real).
    """
    if opiniones is None or opiniones.empty:
        logger.warning("No hay opiniones para preparar dimensiones/hechos.")
        return {}, pd.DataFrame()

    datos = opiniones.copy()
    datos["Fecha"] = pd.to_datetime(datos["Fecha"], errors="coerce")
    # IdCliente/IdProducto pueden venir como codigos "C019"/"P003" en algunas
    # fuentes; ya se normalizaron a numero en unificar_opiniones, pero se
    # fuerza aqui tambien por si acaso vienen mezclados con enteros.
    datos["IdCliente"] = pd.to_numeric(datos["IdCliente"], errors="coerce")
    datos["IdProducto"] = pd.to_numeric(datos["IdProducto"], errors="coerce")

    antes = len(datos)
    datos = datos.dropna(subset=["IdCliente", "IdProducto", "Fecha"])
    descartados = antes - len(datos)
    if descartados > 0:
        logger.warning(
            f"{descartados} opiniones descartadas por no tener "
            f"IdCliente, IdProducto o Fecha válidos."
        )

    # --- Validar que IdCliente / IdProducto existan en el catalogo real ---
    # (Dim_Cliente / Dim_Producto tienen FK NOT NULL; una fuente con datos
    # de prueba puede traer IDs fuera de rango que romperian el INSERT)
    clientes_validos = set(pd.read_csv(os.path.join(DATA_DIR, "clients.csv"))["IdCliente"])
    productos_validos = set(pd.read_csv(os.path.join(DATA_DIR, "products.csv"))["IdProducto"])

    antes = len(datos)
    datos = datos[
        datos["IdCliente"].isin(clientes_validos) & datos["IdProducto"].isin(productos_validos)
    ]
    invalidos = antes - len(datos)
    if invalidos > 0:
        logger.warning(
            f"{invalidos} opiniones descartadas por IdCliente/IdProducto "
            f"que no existen en Dim_Cliente/Dim_Producto (dato de origen fuera de catalogo)."
        )

    # --- Dim_Fuente: un id por cada TipoFuente presente ---
    tipos_fuente = sorted(datos["TipoFuente"].dropna().unique())
    mapa_fuente = {tipo: i + 1 for i, tipo in enumerate(tipos_fuente)}
    dim_fuente = pd.DataFrame({
        "IdFuente": list(mapa_fuente.values()),
        "TipoFuente": list(mapa_fuente.keys()),
    })

    # --- Dim_Plataforma: un id por cada Plataforma presente ---
    plataformas = sorted(datos["Plataforma"].dropna().unique())
    mapa_plataforma = {p: i + 1 for i, p in enumerate(plataformas)}
    dim_plataforma = pd.DataFrame({
        "IdPlataforma": list(mapa_plataforma.values()),
        "NombrePlataforma": list(mapa_plataforma.keys()),
    })

    # --- Dim_Tiempo: un id por cada fecha distinta (formato YYYYMMDD) ---
    fechas = sorted(datos["Fecha"].dt.date.unique())
    dim_tiempo = pd.DataFrame({"Fecha": fechas})
    dim_tiempo["IdTiempo"] = dim_tiempo["Fecha"].apply(lambda f: int(f.strftime("%Y%m%d")))
    dim_tiempo["Anio"] = dim_tiempo["Fecha"].apply(lambda f: f.year)
    dim_tiempo["Trimestre"] = dim_tiempo["Fecha"].apply(lambda f: (f.month - 1) // 3 + 1)
    dim_tiempo["Mes"] = dim_tiempo["Fecha"].apply(lambda f: f.month)
    dim_tiempo["NombreMes"] = dim_tiempo["Mes"].apply(lambda m: MESES[m - 1])
    dim_tiempo["Dia"] = dim_tiempo["Fecha"].apply(lambda f: f.day)
    dim_tiempo["DiaSemana"] = dim_tiempo["Fecha"].apply(lambda f: DIAS_SEMANA[f.weekday()])
    dim_tiempo = dim_tiempo[["IdTiempo", "Fecha", "Anio", "Trimestre", "Mes", "NombreMes", "Dia", "DiaSemana"]]

    # --- Dim_Sentimiento: catálogo fijo ---
    mapa_sentimiento = {s: i + 1 for i, s in enumerate(SENTIMIENTOS_BASE)}
    dim_sentimiento = pd.DataFrame({
        "IdSentimiento": list(mapa_sentimiento.values()),
        "Clasificacion": list(mapa_sentimiento.keys()),
    })

    # --- Fact_Opiniones ---
    clasificacion = datos["Clasificacion"].fillna("No clasificado")
    clasificacion = clasificacion.where(clasificacion.isin(SENTIMIENTOS_BASE), "No clasificado")

    hechos = pd.DataFrame({
        "IdOpinion": range(1, len(datos) + 1),
        "IdCliente": datos["IdCliente"].astype(int),
        "IdProducto": datos["IdProducto"].astype(int),
        "IdFuente": datos["TipoFuente"].map(mapa_fuente).astype(int),
        "IdPlataforma": datos["Plataforma"].map(mapa_plataforma),
        "IdTiempo": datos["Fecha"].dt.date.apply(lambda f: int(f.strftime("%Y%m%d"))),
        "IdSentimiento": clasificacion.map(mapa_sentimiento),
        "Comentario": datos["Comentario"].fillna(""),
        "PuntajeSatisfaccion": pd.to_numeric(datos["Puntaje"], errors="coerce").round().astype("Int64"),
    })

    dims = {
        "Dim_Fuente": dim_fuente,
        "Dim_Plataforma": dim_plataforma,
        "Dim_Tiempo": dim_tiempo,
        "Dim_Sentimiento": dim_sentimiento,
    }

    logger.info(
        f"Preparados: {len(dim_fuente)} fuentes, {len(dim_plataforma)} plataformas, "
        f"{len(dim_tiempo)} fechas, {len(dim_sentimiento)} sentimientos, "
        f"{len(hechos)} hechos."
    )
    return dims, hechos
