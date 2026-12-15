from abc import ABC, abstractmethod
class Animal(ABC):

    @abstractmethod
    def parler(self):
        raise NotImplementedError
