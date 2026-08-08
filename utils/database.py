from sqlalchemy import create_engine
from config.config import DB_SERVER, DB_DATABASE, DB_DATABASE_DW, DB_USER, DB_PASSWORD, DB_DRIVER

# Conexion a la base TRANSACCIONAL (fuente: tabla Opiniones y relacionadas)
connection_string = (
    f"mssql+pyodbc://{DB_USER}:{DB_PASSWORD}"
    f"@{DB_SERVER}/{DB_DATABASE}"
    f"?driver={DB_DRIVER.replace(' ', '+')}"
)
engine = create_engine(connection_string)

# Conexion a la base ANALITICA / Data Warehouse (destino: Dim_* y Fact_Opiniones)
dw_connection_string = (
    f"mssql+pyodbc://{DB_USER}:{DB_PASSWORD}"
    f"@{DB_SERVER}/{DB_DATABASE_DW}"
    f"?driver={DB_DRIVER.replace(' ', '+')}"
)
dw_engine = create_engine(dw_connection_string)
