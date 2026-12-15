from abc import ABC, abstractmethod
from paiement import Paiement
class Crypto(Paiement):

    def __init__(self, montant, portefeuille, devise):
        super().__init__(montant)
        if not portefeuille.strip() or not devise.strip():
            raise ValueError('Le portefeuille et la devise sont obligatoires.')
        self.portefeuille = portefeuille
        self.devise = devise.upper()

    def payer(self):
        return f'Crypto {self.devise} : paiement de {self.montant:.2f} € accepté.'
