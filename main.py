from abc import ABC, abstractmethod
import math
import unittest
import re
from paiements import CarteBancaire, PayPal, Crypto

from animal import Animal
from chien import Chien
from chat import Chat
from vache import Vache
from robot import Robot
from paiement import Paiement
from carte_bancaire import CarteBancaire
from pay_pal import PayPal
from crypto import Crypto

def traiter_paiements(paiements):
    return [paiement.payer() for paiement in paiements]

def main():
    animaux = [Chien(), Chat(), Vache(), Robot()]
    for animal in animaux:
        print(animal.parler())
    paiements = [CarteBancaire(50, '1234 5678 9012 3456'), PayPal(29.99, 'amina@example.com'), Crypto(100, 'wallet-demo-01', 'eth')]
    for resultat in traiter_paiements(paiements):
        print(resultat)

if __name__ == "__main__":
    main()
