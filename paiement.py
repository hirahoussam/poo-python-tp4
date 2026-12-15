from abc import ABC, abstractmethod
class Paiement(ABC):

    def __init__(self, montant):
        if montant <= 0:
            raise ValueError('Le montant doit être strictement positif.')
        self._montant = float(montant)

    @property
    def montant(self):
        return self._montant

    @abstractmethod
    def payer(self):
        raise NotImplementedError
