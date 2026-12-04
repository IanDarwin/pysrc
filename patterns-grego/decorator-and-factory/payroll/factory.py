"""
Payroll factor constructs decorator chain based on input profile.
"""
from payroll.employee import Employee
from payroll.decorators import CharityDonation, HourlyExempt, HourlyOvertime, Taxes
from payroll.decorators import HealthClub, RetirementSavings, SalesCommission


class Factory:
    """ Factory class to construct decorator chain. """

    @classmethod
    def create_payee(cls, name=None, base_pay=None, regular_hours=40, verbose=False):
        """ Create an employee as the start of the decorator chain. """
        if name is None:
            raise ValueError("name cannot be None")
        if base_pay is None:
            raise ValueError("base_pay amount cannot be None")
        cls.payee = Employee(name, base_pay, regular_hours)     # default is salaried employee
        cls.verbose = verbose
        if cls.verbose:
            print(cls.payee)
        return cls.payee

    @staticmethod
    def compute_income(hourly=False, exempt=True, hours_worked=None,
                       commission=False, total_sales=None):
        """ Build the decorator chain for income. """
        if commission and hourly and not exempt:
            raise ValueError("Hourly Commissioned must be exempt")
        if hourly and (hours_worked is None or hours_worked < 0):
            raise ValueError("hours_worked must be provided for hourly pay.")

        if hourly:
            if exempt:
                payee = HourlyExempt(payee, hours_worked)
            else:
                payee = HourlyOvertime(payee, hours_worked)
            if verbose:
                print(payee)

        if commission:
            if total_sales is None:
                raise ValueError("total_sales ")
            payee = SalesCommission(payee, total_sales)
            if verbose:
                print(payee)

        return payee

    @staticmethod
    def calculate_taxes(payee=None, tax_withholding=False, retirement_savings=False,
                        charity=False, donation=None, verbose=False):
        """ Build the decorator chain for a specific employee profile. """
        if payee is None:
            raise ValueError("payee must be provided")
        if not tax_withholding:
            if charity or retirement_savings:
                raise ValueError("Retirement savings and charity donations require tax withholding")
        if charity and donation is None:
            raise ValueError("A donation amount must be given for charity deduction")

        if retirement_savings:
            payee = RetirementSavings(payee)
            if verbose:
                print(payee)

        if charity:
            payee = CharityDonation(payee, donation)
            if verbose:
                print(payee)

        if tax_withholding:
            payee = Taxes(payee)
            if verbose:
                print(payee)

        return payee

    @staticmethod
    def add_miscellaneous(payee=None, health_club=False, verbose=False):
        """ Build the decorator chain for a other items. """
        if payee is None:
            raise ValueError("payee cannot be None")

        if health_club:
            payee = HealthClub(payee)
            if verbose:
                print(payee)

        return payee
