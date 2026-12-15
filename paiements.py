from carte_bancaire import CarteBancaire
from crypto import Crypto
from paypal import PayPal


def traiter_paiements(liste):
    confirmations = []
    for paiement in liste:
        confirmation = paiement.payer()
        print(confirmation)
        confirmations.append(confirmation)
    return confirmations
