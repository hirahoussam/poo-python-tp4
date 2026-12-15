import unittest

from paiements import CarteBancaire, Crypto, PayPal, traiter_paiements


class TestPaiements(unittest.TestCase):
    def test_confirmation_carte_bancaire(self):
        paiement = CarteBancaire(50, '4111111111111111', '123')
        message = paiement.payer()
        self.assertIn('carte bancaire', message.lower())
        self.assertIn('50.00', message)

    def test_confirmation_paypal(self):
        paiement = PayPal(29.99, 'amina@example.com', 'token-demo')
        message = paiement.payer()
        self.assertIn('paypal', message.lower())
        self.assertIn('29.99', message)

    def test_confirmation_crypto(self):
        paiement = Crypto(100, 'wallet-demo', 'BTC')
        message = paiement.payer()
        self.assertIn('crypto', message.lower())
        self.assertIn('100.00', message)

    def test_montant_non_positif(self):
        with self.assertRaises(ValueError):
            CarteBancaire(0, '4111111111111111', '123')

    def test_numero_de_carte_invalide(self):
        with self.assertRaises(ValueError):
            CarteBancaire(10, '4111111111111112', '123')

    def test_cvv_invalide(self):
        with self.assertRaises(ValueError):
            CarteBancaire(10, '4111111111111111', '12')

    def test_traiter_liste_heterogene(self):
        liste = [
            CarteBancaire(50, '4111111111111111', '123'),
            PayPal(25, 'test@example.com', 'token-demo'),
            Crypto(10, 'wallet-demo', 'ETH'),
        ]
        confirmations = traiter_paiements(liste)
        self.assertEqual(len(confirmations), 3)


if __name__ == '__main__':
    unittest.main()
