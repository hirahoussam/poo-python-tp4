from paiement import Paiement
class Crypto(Paiement):

    def __init__(self, montant, wallet_id, reseau):
        super().__init__(montant)
        if not wallet_id.strip() or not reseau.strip():
            raise ValueError('L’identifiant du portefeuille et le réseau sont obligatoires.')
        self._wallet_id = wallet_id.strip()
        self._reseau = reseau.strip().upper()

    def payer(self):
        return f'Paiement Crypto sur le réseau {self._reseau} de {self.montant:.2f} € confirmé.'
