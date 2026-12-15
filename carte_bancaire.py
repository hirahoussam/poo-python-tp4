from paiement import Paiement
class CarteBancaire(Paiement):

    def __init__(self, montant, numero, cvv):
        super().__init__(montant)
        chiffres = numero.replace(' ', '').replace('-', '')
        if not chiffres.isdigit() or not 12 <= len(chiffres) <= 19:
            raise ValueError('Numéro de carte invalide.')
        total = 0
        parite = len(chiffres) % 2
        for index, chiffre in enumerate(chiffres):
            valeur = int(chiffre)
            if index % 2 == parite:
                valeur *= 2
                if valeur > 9:
                    valeur -= 9
            total += valeur
        if total % 10 != 0:
            raise ValueError('Le numéro de carte ne passe pas la vérification Luhn.')
        if not cvv.isdigit() or len(cvv) not in (3, 4):
            raise ValueError('Le CVV doit contenir trois ou quatre chiffres.')
        self._numero = chiffres
        self._cvv = cvv

    def payer(self):
        return f'Paiement par carte bancaire de {self.montant:.2f} € confirmé.'
