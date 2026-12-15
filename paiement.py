from abc import ABC, abstractmethod
class Paiement(ABC):

    def __init__(self, montant):
        if montant <= 0:
            raise ValueError('Le montant doit être strictement positif.')
        self.montant = float(montant)

    @abstractmethod
    def payer(self):
        raise NotImplementedError
