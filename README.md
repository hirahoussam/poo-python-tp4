# tp 4 : polymorphisme

Le TP utilise une classe abstraite Paiement et trois sous-classes : CarteBancaire, PayPal et Crypto. La fonction `traiter_paiements` traite une liste contenant plusieurs types de paiements avec le meme appel `payer()`.

## Fichiers

- `paiement.py` : classe abstraite Paiement
- `carte_bancaire.py` : paiement par carte et verification Luhn
- `paypal.py` : paiement PayPal avec e-mail et token
- `crypto.py` : paiement crypto avec portefeuille et reseau
- `paiements.py` : imports des modes de paiement et fonction `traiter_paiements`
- `main.py` : demonstration avec deux paiements de chaque type
- `test_paiements.py` : tests unitaires

## Lancement

Depuis ce dossier :

```text
python main.py
```

## Tests

Depuis ce dossier :

```text
python -m unittest test_paiements.py
```
