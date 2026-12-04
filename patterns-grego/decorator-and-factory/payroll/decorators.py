"""
Decorators for various pay options for different types of employee
Note that the print statements and initialization of basic employee
information would not be necessary.
"""
from payroll.employee import IPayable


class Decorator(IPayable):
    """ Decorator base class with common forwarding functions """
    def __init__(self, employee):
        self.employee = employee

    def calculate_take_home_pay(self):
        return self.employee.calculate_take_home_pay()

    def get_name(self):
        return self.employee.get_name()

    def get_base_pay(self):
        return self.employee.get_base_pay()

    def get_regular_hours(self):
        return self.employee.get_regular_hours()

    @property
    def name(self):
        """ name property to simplify call to get_name() """
        return self.get_name()

    @property
    def regular_hours(self):
        """ regular hours property to simplify call to get_regular_hours() """
        return self.get_regular_hours()

    @property
    def base_pay(self):
        """ base pay property to simplify calls to get_base_pay() """
        return self.get_base_pay()

    @property
    def take_home_pay(self):
        """ take home pay property to simplify calls to calculate_take_home_pay() """
        return self.calculate_take_home_pay()


class HourlyExempt(Decorator):
    """ Exempt hourly employee decorator. """
    def __init__(self, employee, hours_worked):
        super().__init__(employee)
        self.hours_worked = hours_worked

    @property
    def take_home_pay(self):
        hourly_rate = self.base_pay / self.regular_hours
        return hourly_rate * self.hours_worked

    def __str__(self):
        temp = f'{self.name:20}  {self.take_home_pay: 9.2f} '
        return temp + f'weekly earnings for {self.hours_worked} hours (exempt)'


class HourlyOvertime(Decorator):
    """ Non-exempt hourly employee decorator. """
    def __init__(self, employee, hours_worked):
        super().__init__(employee)
        self.hours_worked = hours_worked

    @property
    def take_home_pay(self):
        hourly_rate = self.base_pay / self.regular_hours
        pay = hourly_rate * self.hours_worked
        if self.hours_worked > self.regular_hours:
            extra_hours = self.hours_worked - self.regular_hours
            pay += extra_hours * hourly_rate * 1.5
        return pay

    def __str__(self):
        temp = f'{self.name:20}  {self.take_home_pay: 9.2f} '
        return temp + f'weekly earnings for {self.hours_worked} hours (overtime)'


class SalesCommission(Decorator):
    """ Commissioned sales decorator. """
    def __init__(self, employee, total_sales):
        super().__init__(employee)
        self.total_sales = total_sales

    @property
    def take_home_pay(self):
        return self.employee.take_home_pay + self.total_sales * .10

    def __str__(self):
        temp = f'{self.name:20}  {self.take_home_pay: 9.2f} '
        return temp + f'with commission for {self.total_sales} in sales'


class RetirementSavings(Decorator):
    """ Retirement savings (401K or IRA) decorator. """
    def __init__(self, employee):
        super().__init__(employee)
        self.dummy = None

    @property
    def take_home_pay(self):
        return self.employee.take_home_pay - (self.employee.take_home_pay * .05)

    def __str__(self):
        return f'{self.name:20}  {self.take_home_pay: 9.2f} retirement savings'


class CharityDonation(Decorator):
    """ Charity donations decorator. """
    def __init__(self, employee, donation):
        super().__init__(employee)
        self.donation = donation

    @property
    def take_home_pay(self):
        return self.employee.take_home_pay - self.donation

    def __str__(self):
        temp = f'{self.name:20}  {self.take_home_pay: 9.2f} '
        return temp + f'after donating {self.donation:.2f} to charity'


class Taxes(Decorator):
    """ The enevitable tax decorator. """
    def __init__(self, employee):
        super().__init__(employee)
        self.tax_withholding = 0.0

    @property
    def take_home_pay(self):
        estimate = self.employee.take_home_pay * 52
        rate = 0.
        if estimate > 250000:
            rate = .45
        elif estimate > 200000:
            rate = .4
        elif estimate > 150000:
            rate = .35
        elif estimate > 100000:
            rate = .3
        elif estimate > 50000:
            rate = .22
        elif estimate > 30000:
            rate = .10

        self.tax_withholding = self.employee.take_home_pay * rate
        return self.employee.take_home_pay - self.tax_withholding

    def __str__(self):
        temp = f'{self.name:20}  {self.take_home_pay: 9.2f} '
        return temp + f'after paying {self.tax_withholding:.2f} in taxes'


class HealthClub(Decorator):
    """ Health club membership decorator. """
    def __init__(self, employee):
        super().__init__(employee)
        self.membership_fee = 7.60

    @property
    def take_home_pay(self):
        return self.employee.take_home_pay - self.membership_fee

    def __str__(self):
        temp = f'{self.name:20}  {self.take_home_pay: 9.2f} '
        return temp + f'after paying {self.membership_fee:.2f} health club dues'
