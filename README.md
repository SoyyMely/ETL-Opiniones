# ETL de Opiniones de Clientes

Sistema ETL en Python que extrae opiniones de clientes desde múltiples fuentes (archivos CSV, SQL Server, API REST), las transforma y las carga en un Data Warehouse con esquema estrella para su análisis.

## Arquitectura

```
Fuentes (CSV, SQL Server, API REST)
        │
        ▼
   Extractores (validan y extraen)
        │
        ▼
   Zona de Staging (CSV temporales)
        │
        ▼
  Transformación (unifica y valida)
        │
        ▼
   Carga al Data Warehouse
   (6 dimensiones + 1 hecho)
```

## Tecnologías

- Python 3.11
- SQL Server (base transaccional + Data Warehouse analítico)
- SQLAlchemy + PyODBC
- Pandas
- Flask (API REST propia)
- Requests
- python-dotenv
- logging (módulo estándar)

## Base de datos

El proyecto usa **dos bases de datos separadas** en el mismo servidor SQL Server:

- **Transaccional** (`DB_Opiniones`): contiene la tabla `Opiniones` y sus relaciones, fuente de uno de los orígenes de datos.
- **Analítica / Data Warehouse** (`DWHOpiniones`): esquema estrella con 6 dimensiones y 1 tabla de hechos. Ver `sql/DWHOpiniones.sql` para el DDL completo.

### Esquema estrella

| Tabla | Descripción |
|---|---|
| `Dim_Cliente` | Catálogo de clientes (`IdCliente`, `NombreCliente`, `Email`, `Pais`, `Edad`, `TipoCliente`) |
| `Dim_Producto` | Catálogo de productos (`IdProducto`, `NombreProducto`, `NombreCategoria`) |
| `Dim_Fuente` | Tipo de origen de la opinión (CSV-Encuestas, CSV-Social, CSV-Reviews, SQL-Server, API-Comentarios) |
| `Dim_Plataforma` | Canal donde se dejó la opinión (Instagram, Twitter, Sitio web, Encuesta, etc.) |
| `Dim_Tiempo` | Calendario para análisis temporal (`IdTiempo` en formato `YYYYMMDD`) |
| `Dim_Sentimiento` | Clasificación de la opinión (Positiva, Negativa, Neutra, No clasificado) |
| `Fact_Opiniones` | Tabla de hechos: una fila por opinión, con las llaves a cada dimensión, el comentario y el puntaje de satisfacción |

## Configuración

1. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```

2. Crea un archivo `.env` en la raíz del proyecto (no se versiona) con este formato:
   ```
   DB_SERVER=TU_SERVIDOR\SQLEXPRESS
   DB_DATABASE=DB_Opiniones
   DB_DATABASE_DW=DWHOpiniones
   DB_USER=sa
   DB_PASSWORD=tu_contraseña
   DB_DRIVER=ODBC Driver 17 for SQL Server
   ```

3. Ejecuta `sql/DWHOpiniones.sql` en tu SQL Server para crear la base de datos analítica y sus tablas.

## Cómo ejecutar

Se necesitan dos procesos corriendo en paralelo:

```bash
# Terminal 1 — levantar la API REST propia
python api/app.py

# Terminal 2 — correr el proceso ETL completo
python main.py
```

El proceso:
1. Extrae de las 5 fuentes (3 CSV + SQL Server + API), validando cada una.
2. Guarda cada fuente extraída en `staging/`.
3. Unifica y valida los datos (descarta registros con llaves fuera de catálogo).
4. Limpia el Data Warehouse (carga tipo *full refresh*, para poder re-ejecutar sin errores de llave duplicada).
5. Carga las 6 dimensiones y la tabla de hechos.
6. Registra todo el proceso en `logs/etl.log` (inicio, fin, registros procesados, errores, tiempo de ejecución).

## Manejo de errores

Cada extractor y loader captura sus propios errores (archivo no encontrado, columnas faltantes, fallas de conexión, etc.) sin detener el proceso completo — si una fuente falla, las demás se siguen extrayendo y cargando, y el error queda registrado en el log.

## Calidad de datos (hallazgos)

Durante el desarrollo se identificaron y manejaron los siguientes problemas en los datos de origen:

- `social_comments.csv` y `web_reviews.csv` referencian clientes/productos con códigos (`C019`, `P003`) en vez del ID numérico — se normalizan automáticamente.
- `surveys_part1.csv` tiene una alta proporción de registros cuyo `IdCliente` no existe en el catálogo de clientes; esos registros se descartan y se reportan en el log, no se cargan al Data Warehouse.
- Aproximadamente el 44% de `social_comments.csv` no trae `IdCliente`, por lo que esas filas tampoco se cargan a `Fact_Opiniones`.

## Autor

[Tu nombre] — Proyecto para [nombre de la materia/institución]
