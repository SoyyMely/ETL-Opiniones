import os

from utils.logger import get_logger

logger = get_logger("staging")

STAGING_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "staging"
)


def guardar_en_staging(nombre_archivo, dataframe):
    
    if dataframe is None or dataframe.empty:
        logger.warning(f"No se guardo '{nombre_archivo}' en staging: no hay datos.")
        return None

    os.makedirs(STAGING_DIR, exist_ok=True)
    ruta_destino = os.path.join(STAGING_DIR, nombre_archivo)

    try:
        dataframe.to_csv(ruta_destino, index=False, encoding="utf-8")
    except Exception as e:
        logger.error(f"Error al guardar '{nombre_archivo}' en staging: {e}")
        raise

    logger.info(
        f"Guardado en staging: '{nombre_archivo}' | Registros: {len(dataframe)}"
    )
    return ruta_destino
