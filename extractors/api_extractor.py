import pandas as pd
import requests

from extractors.extractor import Extractor
from utils.exceptions import ApiExtractionError, ArchivoVacioError
from utils.logger import get_logger

logger = get_logger("api_extractor")


class ApiExtractor(Extractor):
    

    def __init__(self, url, timeout=10):
        self.url = url
        self.timeout = timeout

    def extract(self):
        logger.info(f"Iniciando extraccion desde API: {self.url}")

        try:
            response = requests.get(self.url, timeout=self.timeout)
            response.raise_for_status()
        except requests.exceptions.Timeout as e:
            logger.error(f"Timeout al consultar la API: {self.url}")
            raise ApiExtractionError(
                f"Tiempo de espera agotado al consultar la API: {self.url}"
            ) from e
        except requests.exceptions.ConnectionError as e:
            logger.error(f"No fue posible conectarse a la API: {self.url}")
            raise ApiExtractionError(
                f"No fue posible conectarse a la API: {self.url}"
            ) from e
        except requests.exceptions.HTTPError as e:
            logger.error(f"Error HTTP ({response.status_code}) al consultar: {self.url}")
            raise ApiExtractionError(
                f"La API respondio con un error HTTP ({response.status_code}): {self.url}"
            ) from e
        except requests.exceptions.RequestException as e:
            logger.error(f"Error inesperado al consultar la API '{self.url}': {e}")
            raise ApiExtractionError(
                f"Error inesperado al consultar la API '{self.url}': {e}"
            ) from e

        try:
            payload = response.json()
        except ValueError as e:
            logger.error(f"Respuesta no es JSON valido: {self.url}")
            raise ApiExtractionError(
                f"La respuesta de la API no es un JSON valido: {self.url}"
            ) from e

        data = pd.DataFrame(payload)

        if data.empty:
            logger.error(f"La API no devolvio registros: {self.url}")
            raise ArchivoVacioError(
                f"La API no devolvio registros: {self.url}"
            )

        logger.info(f"Extraccion exitosa desde API | Registros: {len(data)}")
        return data
