"""
IPayable interface for decorator construction sample
"""
from abc import ABCMeta, abstractmethod


class IPayable(metaclass=ABCMeta):
    """ Interface for any object that can be paid including Employee. """

    @abstractmethod
    def calculate_take_home_pay(self):
        """ Calculated take home pay after deductions """

    @abstractmethod
    def get_base_pay(self):
        """ Payee weekly base pay """

    @abstractmethod
    def get_regular_hours(self):
        """ Regular weekly hours """

    @abstractmethod
    def get_name(self):
        """ Name of payee """


class Employee(IPayable):
    """ Basic employee class - default is salaried paid weekly. """
    def __init__(self, name, base_pay, regular_hours=40):
        super().__init__()
        self.name = name
        self.base_pay = base_pay
        self.regular_hours = regular_hours

    def get_name(self):
        return self.name

    def get_base_pay(self):
        return self.base_pay

    def get_regular_hours(self):
        return self.regular_hours

    def calculate_take_home_pay(self):
        return self.base_pay

    @property
    def take_home_pay(self):
        """ property to simplify calls to calculate_take_home_pay() """
        return self.calculate_take_home_pay()

    def __str__(self):
        temp = f'{self.name:20}  {self.take_home_pay: 9.2f} '
        return temp + f'base pay for {self.regular_hours} regular hours'
