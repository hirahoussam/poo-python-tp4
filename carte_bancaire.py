from abc import ABC, abstractmethod
from paiement import Paiement
class CarteBancaire(Paiement):

    def __init__(self, montant, numero):
        super().__init__(montant)
        chiffres = numero.replace(' ', '').replace('-', '')
        if not chiffres.isdigit() or not 12 <= len(chiffres) <= 19:
            raise ValueError('Numéro de carte invalide.')
        self.numero = chiffres

    def payer(self):
        return f'Carte bancaire : paiement de {self.montant:.2f} € accepté.'
