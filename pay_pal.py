from abc import ABC, abstractmethod
from paiement import Paiement
class PayPal(Paiement):

    def __init__(self, montant, email):
        super().__init__(montant)
        if '@' not in email or '.' not in email.rsplit('@', 1)[-1]:
            raise ValueError('Adresse e-mail PayPal invalide.')
        self.email = email

    def payer(self):
        return f'PayPal : paiement de {self.montant:.2f} € accepté pour {self.email}.'
