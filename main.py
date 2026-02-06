#1

from abc import ABC,abstractmethod
class Order(ABC):
    def __init__(self,order_id,price):
        self.__order_id=order_id
        self.__price=price

    @property
    def order_id(self):
        return self.__order_id

    @order_id.setter
    def order_id(self,value):
        if type(value) is str:
            self.__order_id=value
        else:
            raise ValueError(f"{value} str bo'lishi kerak")

    @order_id.deleter
    def order_id(self):
        del self.__order_id

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self,value):
        if type(value) is int:
            self.__price=value
        else:
            raise ValueError(f"{value} int bo'lishi kerak")

    @price.deleter
    def price(self):
        del self.__price

    def get_order_info(self):
        return f"ID: {self.order_id}, Narx: {self.price}"

    @abstractmethod
    def calculate_total(self):
        pass

class Foodorder(Order):
    def calculate_total(self):
        service=20000
        return self.price+service

class Electronicsorder(Order):
    def calculate_total(self):
        tax=150_000
        return self.price+tax

orders = [
    Foodorder(1234, 150000),
    Electronicsorder(2345, 100_000)
]

for order in orders:
    print(order.get_order_info())

#2
from abc import ABC, abstractmethod
class Character(ABC):
    def __init__(self,name,health):
        self.__name=name
        self.__health=health

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self,value):
        if type(value) is str:
            self.__name=value
        else:
            raise ValueError(f"{value} str bo'lishi kerak")

    @name.deleter
    def name(self):
        del self.__name

    @property
    def health(self):
        return self.__health

    @health.setter
    def health(self,value):
        if type(value) is str:
            self.__health=value
        else:
            raise ValueError(f"{value} str bo'lishi kerak")

    @health.setter
    def health(self):
        del self.__health

    def get_status(self):
        return f"{self.name},Health: {self.health}"

    @abstractmethod
    def attack(self):
        pass

class Warrior(Character):
    def attack(self):
        print(f"Warrior {self.name} attack with sword")


class Mage(Character):
    def attack(self):
        print(f"Mage {self.name}, casts a spell")

class Archer(Character):
    def attack(self):
        print(f"Archer {self.name} shoots an arrow")

characters = [
    Warrior("Abdulloh", 100),
    Mage("Abror", 80),
    Archer("Toxir", 90)
]

for character in characters:
    character.attack()
