import os

import pandas as pd
from sqlalchemy.exc import SQLAlchemyError

from loaders.loader import Loader
from utils.database import dw_engine
from utils.exceptions import LoadError
from utils.logger import get_logger

logger = get_logger("dimension_loader")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")


class DimensionLoader(Loader):
   

    def __init__(self, dims_generadas):
        
        self.dims_generadas = dims_generadas or {}

    def load(self):
        self._cargar_clientes()
        self._cargar_productos()
        for tabla, df in self.dims_generadas.items():
            self._insertar(df, tabla)
        logger.info("Carga de dimensiones finalizada.")

    def _insertar(self, dataframe, tabla):
        if dataframe is None or dataframe.empty:
            logger.warning(f"'{tabla}' no recibió datos, no se cargó nada.")
            return
        try:
            dataframe.to_sql(tabla, con=dw_engine, if_exists="append", index=False)
        except SQLAlchemyError as e:
            logger.error(f"Error al cargar la dimensión '{tabla}': {e}")
            raise LoadError(f"Error al cargar la dimensión '{tabla}': {e}") from e

        logger.info(f"Dimensión cargada: '{tabla}' | Registros: {len(dataframe)}")

    def _cargar_clientes(self):
        clientes = pd.read_csv(os.path.join(DATA_DIR, "clients.csv"))
        dim = pd.DataFrame({
            "IdCliente": clientes["IdCliente"],
            "NombreCliente": clientes["Nombre"],
            "Email": clientes["Email"],
            "Pais": None,
            "Edad": None,
            "TipoCliente": None,
        })
        self._insertar(dim, "Dim_Cliente")

    def _cargar_productos(self):
        productos = pd.read_csv(os.path.join(DATA_DIR, "products.csv"))
        dim = pd.DataFrame({
            "IdProducto": productos["IdProducto"],
            "NombreProducto": productos["Nombre"],
            "NombreCategoria": productos["Categoría"],
        })
        self._insertar(dim, "Dim_Producto")
