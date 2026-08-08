import time

from extractors.csv_extractor import CsvExtractor
from extractors.database_extractor import DatabaseExtractor
from extractors.api_extractor import ApiExtractor
from loaders.dimension_loader import DimensionLoader
from loaders.fact_loader import FactLoader
from utils.exceptions import ExtractionError, LoadError
from utils.logger import get_logger
from utils.staging import guardar_en_staging
from utils.transform import unificar_opiniones, preparar_dimensiones_y_hechos
from utils.reset_dw import limpiar_datawarehouse

logger = get_logger("main")


def extraer_csv(errores):
    """Extrae los 3 archivos CSV fuente, validando sus columnas requeridas."""
    resultados = {}

    fuentes = {
        "encuestas": (
            "data/surveys_part1.csv",
            ["IdOpinion", "IdCliente", "IdProducto", "Fecha", "Comentario"],
        ),
        "social": (
            "data/social_comments.csv",
            ["IdComment", "IdCliente", "IdProducto", "Fuente", "Fecha", "Comentario"],
        ),
        "reviews": (
            "data/web_reviews.csv",
            ["IdReview", "IdCliente", "IdProducto", "Fecha", "Comentario", "Rating"],
        ),
    }

    for nombre, (ruta, columnas) in fuentes.items():
        try:
            extractor = CsvExtractor(ruta, required_columns=columnas)
            resultados[nombre] = extractor.extract()
        except ExtractionError as e:
            logger.error(f"Fallo la extraccion de '{nombre}': {e}")
            errores.append(f"CSV [{nombre}]: {e}")

    return resultados


def extraer_base_datos(errores):
    try:
        db = DatabaseExtractor("SELECT * FROM Opiniones")
        return db.extract()
    except ExtractionError as e:
        logger.error(f"Fallo la extraccion desde SQL Server: {e}")
        errores.append(f"SQL Server: {e}")
        return None


def extraer_api(errores):
    try:
        api = ApiExtractor("http://127.0.0.1:5000/comentarios")
        return api.extract()
    except ExtractionError as e:
        logger.error(f"Fallo la extraccion desde la API: {e}")
        errores.append(f"API: {e}")
        return None


def guardar_staging(csvs, opiniones_db, comentarios_api, errores):
    
    mapa_nombres = {
        "encuestas": "surveys.csv",
        "social": "social_comments.csv",
        "reviews": "web_reviews.csv",
    }

    for clave, df in csvs.items():
        try:
            guardar_en_staging(mapa_nombres.get(clave, f"{clave}.csv"), df)
        except Exception as e:
            errores.append(f"Staging [{clave}]: {e}")

    try:
        guardar_en_staging("opiniones.csv", opiniones_db)
    except Exception as e:
        errores.append(f"Staging [opiniones]: {e}")

    try:
        guardar_en_staging("comentarios_api.csv", comentarios_api)
    except Exception as e:
        errores.append(f"Staging [comentarios_api]: {e}")


def cargar_datawarehouse(csvs, opiniones_db, comentarios_api, errores):
    """
    Unifica las opiniones ya extraídas (las 5 fuentes), prepara las
    dimensiones y la tabla de hechos con el esquema real del Data
    Warehouse, y las carga: primero las dimensiones, luego el hecho
    (que depende de las llaves generadas al preparar las dimensiones).
    """
    opiniones_unificadas = unificar_opiniones(csvs, opiniones_db, comentarios_api)
    dims, hechos = preparar_dimensiones_y_hechos(opiniones_unificadas)

    try:
        limpiar_datawarehouse()
        DimensionLoader(dims).load()
        FactLoader(hechos).load()
    except LoadError as e:
        logger.error(f"Falló la carga al Data Warehouse: {e}")
        errores.append(f"Carga DW: {e}")


def main():
    inicio = time.time()
    errores = []
    logger.info("=== Inicio del proceso ETL ===")

    csvs = extraer_csv(errores)
    opiniones_db = extraer_base_datos(errores)
    comentarios_api = extraer_api(errores)

    guardar_staging(csvs, opiniones_db, comentarios_api, errores)
    cargar_datawarehouse(csvs, opiniones_db, comentarios_api, errores)

    # --- Conteo total de registros procesados ---
    total_registros = sum(len(df) for df in csvs.values())
    if opiniones_db is not None:
        total_registros += len(opiniones_db)
    if comentarios_api is not None:
        total_registros += len(comentarios_api)

    duracion = time.time() - inicio

    logger.info(f"Registros totales procesados: {total_registros}")
    logger.info(f"Errores encontrados: {len(errores)}")
    for err in errores:
        logger.warning(f"Detalle de error: {err}")
    logger.info(f"Tiempo total de ejecucion: {duracion:.2f} segundos")
    logger.info("=== Fin del proceso ETL ===")


if __name__ == "__main__":
    main()
