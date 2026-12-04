"""
This is a sample program to allow the decorator chain to be constructed interactively.
"""
from payroll.factory import Factory


class InteractiveBuilder:
    """ Class to interactively orchestrate the building of a decorator chain. """
    @staticmethod
    def build_profile():
        """ This method will interactively build a decorator chain. """
        args = { }
        args["name"] = input("Employee name? ")
        args["base_pay"] = float(input("Weekly salary or base pay? "))
        e_type = int(input("1 salaried, 2 hourly exempt, 3 hourly overtime? "))
        if e_type == 2:
            args["hourly"] = True
            args["exempt"] = True
        if e_type == 3:
            args["hourly"] = True
            args["exempt"] = False
        if e_type != 1:
            args["hours_worked"] = float(input("Hours worked this week? "))
        e_type = input("Any sales commission, Yes or No? ").upper()
        if e_type.startswith("Y"):
            args["commission"] = True
            args["total_sales"] = float(input("Total commissionable sales amount? "))
        args["tax_withholding"] = True
        donation = float(input("Amount of charitable donations made this week? "))
        if donation > 0:
            args["charity"] = True
            args["donation"] = donation
        e_type = input("Auto deposit for a 401K or IRA, Yes or No? ").upper()
        args["retirement_savings"] = e_type.startswith("Y")
        e_type = input("Enrolled in company sponsored health club, Yes or No? ").upper()
        args["health_club"] = e_type.startswith("Y")
        args["verbose"] = True

        return Factory.build_payee(**args)


if __name__ == "__main__":
    profile = InteractiveBuilder.build_profile()
    print(f'Net take home pay will be ${profile.take_home_pay: .2f}')
