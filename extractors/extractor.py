from abc import ABC, abstractmethod


class Extractor(ABC):


    @abstractmethod
    def extract(self):
        """Obtiene los datos desde la fuente correspondiente y retorna un DataFrame."""
        pass

    def validate(self, data):
    
        if data is None or data.empty:
            raise ValueError("El extractor no obtuvo registros para procesar.")
        return True
