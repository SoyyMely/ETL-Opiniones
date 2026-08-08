from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from utils.database import dw_engine
from utils.exceptions import LoadError
from utils.logger import get_logger

logger = get_logger("reset_dw")

# Orden importante: primero la tabla de hechos (tiene las FK),
# luego las dimensiones (son referenciadas por esas FK).
TABLAS_EN_ORDEN = [
    "Fact_Opiniones",
    "Dim_Cliente",
    "Dim_Producto",
    "Dim_Fuente",
    "Dim_Plataforma",
    "Dim_Tiempo",
    "Dim_Sentimiento",
]


def limpiar_datawarehouse():
    
    try:
        with dw_engine.begin() as conn:
            for tabla in TABLAS_EN_ORDEN:
                conn.execute(text(f"DELETE FROM {tabla}"))
        logger.info("Data Warehouse limpiado antes de la carga (full refresh).")
    except SQLAlchemyError as e:
        logger.error(f"Error al limpiar el Data Warehouse antes de cargar: {e}")
        raise LoadError(f"Error al limpiar el Data Warehouse antes de cargar: {e}") from e
