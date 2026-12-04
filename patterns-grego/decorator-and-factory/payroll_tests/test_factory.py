"""
Test to exercise and validate the profile builder factory.
"""
import unittest
from payroll.factory import Factory


class TestFactory(unittest.TestCase):
    """ Test methods to validate the payroll decorator chain factory. """
    def test_no_name(self):
        """ Exception if no name provided. """
        with self.assertRaises(ValueError):
            Factory.create_payee()

    def test_no_base_pay(self):
        """ Exception if no base pay given. """
        with self.assertRaises(ValueError):
            Factory.create_payee(name="Test")

    def test_salaried_no_deductions(self):
        """ Plain salaried employee. """
        payee = Factory.create_payee(name="Salaried", base_pay=4200)
        self.assertEqual("Salaried", payee.name)
        self.assertEqual(4200, payee.base_pay)
        self.assertEqual(4200, payee.take_home_pay)
        print(payee)

    def test_hourly_without_hours_provided_exception(self):
        """ Hourly without hours worked exception. """
        with self.assertRaises(ValueError):
            payee = Factory.create_payee(name="Test", base_pay=600)
            Factory.compute_income(payee, hourly=True)

    def test_hourly_exempt(self):
        """ Exempt hourly employee. """
        payee = Factory.create_payee(name="Hourly Exempt", base_pay=600)
        payee = Factory.compute_income(payee, hourly=True, hours_worked=50)
        self.assertEqual(750, payee.take_home_pay)
        print(payee)

    def test_hourly_overtime(self):
        """ Non-exempt hourly employee. """
        payee = Factory.create_payee(name="Hourly Overtime", base_pay=600)
        payee = Factory.compute_income(payee, hourly=True, exempt=False, hours_worked=50)
        self.assertEqual(975, payee.take_home_pay)
        print(payee)

    def test_commission_without_total_sales_provided(self):
        """ Exception if commission without total sales. """
        with self.assertRaises(ValueError):
            payee = Factory.create_payee(name="No sales", base_pay=2000)
            Factory.calculate_taxes(payee, charity=True)

    def test_salaried_with_sales_commission(self):
        """ Salaried with commission. """
        payee = Factory.create_payee(name="Salaried Commissioned", base_pay=2000)
        payee = Factory.compute_income(payee, commission=True, total_sales=10000)
        self.assertEqual(3000,payee.take_home_pay)
        print(payee)

    def test_hourly_with_sales_commission(self):
        """ Hourly with sales commission. """
        payee = Factory.create_payee(name="Hourly Commissioned", base_pay=1000)
        payee = Factory.compute_income(payee, hourly=True, hours_worked=40,
                                       commission=True, total_sales=10000)
        self.assertEqual(2000, payee.take_home_pay)
        print(payee)

    def test_that_commissioned_must_be_exempt(self):
        """ Exception if commissioned not salaried or hourly exempt. """
        with self.assertRaises(ValueError):
            payee = Factory.create_payee(name="Test", base_pay=1000)
            Factory.compute_income(payee, hourly=True, exempt=False, hours_worked=40,
                                   commission=True, total_sales=10000)

    def test_charity_without_tax_withholding(self):
        """ Exception if charity without tax withholding. """
        with self.assertRaises(ValueError):
            payee = Factory.create_payee(name="Charity no tax", base_pay=4200)
            Factory.calculate_taxes(payee, charity=True)

    def test_retirement_savings_without_tax_withholding(self):
        """ Exception if retirement savings without tax withholding. """
        with self.assertRaises(ValueError):
            payee = Factory.create_payee(name="Retirement no tax", base_pay=4200)
            Factory.calculate_taxes(payee, retirement_savings=True)

    def test_charity_without_donation(self):
        """ Exception if charity without donation amount. """
        with self.assertRaises(ValueError):
            payee = Factory.create_payee(name="Charity no donation", base_pay=4200)
            Factory.calculate_taxes(payee, tax_withholding=True, charity=True)

    def test_salaried_with_tax_withholding(self):
        """ Taxed salaried. """
        payee = Factory.create_payee(name="Salaried Taxed", base_pay=1000)
        payee = Factory.calculate_taxes(payee, tax_withholding=True)
        self.assertEqual(780, payee.take_home_pay)
        print(payee)

    def test_salaried_with_tax_withholding_and_retirement_savings(self):
        """ Salaried, taxed with retirement savings. """
        payee = Factory.create_payee(name="Retirement Savings", base_pay=1000)
        payee = Factory.calculate_taxes(payee, tax_withholding=True, retirement_savings=True)
        self.assertEqual(855, payee.take_home_pay)
        print(payee)

    def test_salaried_with_tax_withholding_and_charity_donation(self):
        """ Salaried, taxed with charity donation. """
        payee = Factory.create_payee(name="Charitable Donation", base_pay=1000)
        payee = Factory.calculate_taxes(payee, tax_withholding=True, charity=True, donation=10)
        self.assertEqual(772.20, payee.take_home_pay)
        print(payee)

    def test_tax_with_retirement_savings_and_charity_donation(self):
        """ Salaried, taxed with both retirement savings and charity donation. """
        payee = Factory.create_payee(name="Charity and Savings", base_pay=1000)
        payee = Factory.calculate_taxes(payee, tax_withholding=True, charity=True,
                                        donation=10, retirement_savings=True)
        self.assertEqual(846.00, payee.take_home_pay)
        print(payee)

    def test_tax_with_retirement_savings_and_charity_donation_and_health_club(self):
        """ Salaried, taxed, with retirement, charity and health club. """
        payee = Factory.create_payee(name="Health Club", base_pay=1000)
        payee = Factory.add_miscellaneous(payee, health_club=True)
        self.assertEqual(1000-7.60, payee.take_home_pay)
        print(payee)
