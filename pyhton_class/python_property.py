class Bank:
    def __init__(self, name, amount):
        self.name = name
        self.amount = amount  # this calls the setter below, so it is validated too

    @property
    def amount(self):
        return self._amount  # read from _amount (not self.amount, that would loop forever)

    @amount.setter
    def amount(self, amount):
        print("Calling inside the setter")
        if not isinstance(amount,(int,float)):
            raise ValueError("Invalid amount ")
        elif amount < 0 :
            raise ValueError("Amount cannot be nagetive")
        else:
            self._amount = amount


bank = Bank("Abhishek", 100)
print("Amount:", bank.amount)

try:
    bank.amount = "abhishek"
except ValueError as e:
    print(e)

print("Amount is still:", bank.amount)

bank.amount = 10000

print("Amount is still:", bank.amount)