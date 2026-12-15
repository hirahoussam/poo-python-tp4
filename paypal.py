from paiement import Paiement


class PayPal(Paiement):
    def __init__(self, montant, email, token):
        super().__init__(montant)
        email = email.strip()
        if '@' not in email or '.' not in email.rsplit('@', 1)[-1]:
            raise ValueError('Adresse e-mail PayPal invalide.')
        if not token.strip():
            raise ValueError('Le token API est obligatoire.')
        self._email = email
        self._token = token.strip()

    def payer(self):
        return f'Paiement PayPal de {self.montant:.2f} € confirmé pour {self._email}.'
