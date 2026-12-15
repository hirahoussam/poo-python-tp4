from abc import ABC, abstractmethod
from animal import Animal
class Chat(Animal):

    def parler(self):
        return 'Miaou !'
