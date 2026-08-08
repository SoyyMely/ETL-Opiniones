class ExtractionError(Exception):
    """Excepción base para errores ocurridos durante la fase de extracción."""
    pass


class ArchivoNoEncontradoError(ExtractionError):
    """Se lanza cuando el archivo CSV a extraer no existe en la ruta indicada."""
    pass


class ColumnasFaltantesError(ExtractionError):
    """Se lanza cuando el CSV no contiene las columnas requeridas."""
    pass


class ArchivoVacioError(ExtractionError):
    """Se lanza cuando el archivo CSV existe pero no contiene registros."""
    pass


class ConexionBaseDatosError(ExtractionError):
    """Se lanza cuando falla la conexión o la consulta a la base de datos."""
    pass


class ApiExtractionError(ExtractionError):
    """Se lanza cuando falla la solicitud a la API o la respuesta es inválida."""
    pass


class LoadError(Exception):
    """Excepción base para errores ocurridos durante la fase de carga al Data Warehouse."""
    pass
