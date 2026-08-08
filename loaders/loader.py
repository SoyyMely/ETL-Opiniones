from abc import ABC, abstractmethod


class Loader(ABC):
    
    @abstractmethod
    def load(self, *args, **kwargs):
        raise NotImplementedError
