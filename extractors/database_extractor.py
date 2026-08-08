import pandas as pd
from sqlalchemy.exc import SQLAlchemyError

from extractors.extractor import Extractor
from utils.database import engine
from utils.exceptions import ConexionBaseDatosError, ArchivoVacioError
from utils.logger import get_logger

logger = get_logger("database_extractor")


class DatabaseExtractor(Extractor):


    def __init__(self, query):
        self.query = query

    def extract(self):
        logger.info(f"Iniciando extraccion desde SQL Server | Query: {self.query}")
        self._validar_query()

        try:
            with engine.connect() as conn:
                data = pd.read_sql(self.query, conn)
        except SQLAlchemyError as e:
            logger.error(f"Error de conexion o consulta a SQL Server: {e}")
            raise ConexionBaseDatosError(
                f"Error al conectar o ejecutar la consulta en SQL Server: {e}"
            ) from e
        except Exception as e:
            logger.error(f"Error inesperado extrayendo desde SQL Server: {e}")
            raise ConexionBaseDatosError(
                f"Error inesperado durante la extraccion desde la base de datos: {e}"
            ) from e

        if data.empty:
            logger.error(f"La consulta no devolvio registros: {self.query}")
            raise ArchivoVacioError(
                f"La consulta no devolvion registros: {self.query}"
            )

        logger.info(f"Extraccion exitosa desde SQL Server | Registros: {len(data)}")
        return data

    def _validar_query(self):
        if not self.query or not self.query.strip():
            raise ValueError("La consulta SQL no puede estar vacia.")
