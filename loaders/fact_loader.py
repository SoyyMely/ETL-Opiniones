from sqlalchemy.exc import SQLAlchemyError

from loaders.loader import Loader
from utils.database import dw_engine
from utils.exceptions import LoadError
from utils.logger import get_logger

logger = get_logger("fact_loader")


class FactLoader(Loader):
    
    def __init__(self, hechos):
        self.hechos = hechos

    def load(self):
        if self.hechos is None or self.hechos.empty:
            logger.warning("No hay hechos para cargar; Fact_Opiniones no se cargó.")
            return

        try:
            self.hechos.to_sql("Fact_Opiniones", con=dw_engine, if_exists="append", index=False)
        except SQLAlchemyError as e:
            logger.error(f"Error al cargar Fact_Opiniones: {e}")
            raise LoadError(f"Error al cargar Fact_Opiniones: {e}") from e

        logger.info(f"Fact_Opiniones cargada | Registros: {len(self.hechos)}")
