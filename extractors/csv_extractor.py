import os
import pandas as pd

from extractors.extractor import Extractor
from utils.exceptions import (
    ArchivoNoEncontradoError,
    ColumnasFaltantesError,
    ArchivoVacioError,
    ExtractionError,
)
from utils.logger import get_logger

logger = get_logger("csv_extractor")


class CsvExtractor(Extractor):
    

    def __init__(self, path, required_columns=None):
        self.path = path
        self.required_columns = required_columns or []

    def extract(self):
        logger.info(f"Iniciando extraccion de CSV: '{self.path}'")
        self._validar_existencia()

        try:
            data = pd.read_csv(self.path)
        except pd.errors.EmptyDataError as e:
            logger.error(f"Archivo vacio o ilegible: '{self.path}' | {e}")
            raise ArchivoVacioError(
                f"El archivo '{self.path}' esta vacio o no tiene contenido legible."
            ) from e
        except pd.errors.ParserError as e:
            logger.error(f"Error de formato al parsear '{self.path}': {e}")
            raise ExtractionError(
                f"Error de formato al parsear '{self.path}': {e}"
            ) from e
        except Exception as e:
            logger.error(f"Error inesperado al leer '{self.path}': {e}")
            raise ExtractionError(
                f"Error inesperado al leer '{self.path}': {e}"
            ) from e

        self._validar_columnas(data)
        self._validar_registros(data)

        logger.info(f"Extraccion exitosa: '{self.path}' | Registros: {len(data)}")
        return data

    def _validar_existencia(self):
        if not os.path.isfile(self.path):
            logger.error(f"Archivo no encontrado: '{self.path}'")
            raise ArchivoNoEncontradoError(
                f"No se encontro el archivo CSV en la ruta: '{self.path}'"
            )

    def _validar_columnas(self, data):
        if not self.required_columns:
            return
        columnas_faltantes = set(self.required_columns) - set(data.columns)
        if columnas_faltantes:
            logger.error(
                f"Columnas faltantes en '{self.path}': {sorted(columnas_faltantes)}"
            )
            raise ColumnasFaltantesError(
                f"Faltan columnas requeridas en '{self.path}': {sorted(columnas_faltantes)}"
            )

    def _validar_registros(self, data):
        if data.empty:
            logger.error(f"Archivo sin registros: '{self.path}'")
            raise ArchivoVacioError(
                f"El archivo '{self.path}' no contiene registros."
            )
