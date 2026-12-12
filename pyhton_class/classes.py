class User:
    bank_total = 0
 
    def __init__(self,name): # dun
        self.name = name
        self.amount = 0
        self.__my_private_data = 'Private' # creating private variable 
    
    def deposit(self,amount):
        self.amount+=amount
        User.bank_total+=amount
    
    def print_details(self):
        print(f"{self.name} Self Amount:{self.amount} Total Bank Amount:{User.bank_total}")
    
    def print_private(self):
        print(self.__my_private_data)

class Bank(User):
    def __init__(self,bank_name,name):
        super().__init__(name)
        self.bank_name = bank_name
    
    def print_bank_details(self):
        print(f"Bank: {self.bank_name}, User Name: {self.name}, User Amount: {self.amount}, Bank total: {User.bank_total}")
    
bank = Bank("Bank Of Badoda","Abhishek")
bank2 = Bank("Axis","SUMIT")
bank.deposit(1000)
bank2.deposit(2000)

# print(bank.amount)
# print(bank.__my_private_data)


class Centerer:
    def fit(self, xs):
        self.mean_ = sum(xs) / len(xs)
    def transform(self, xs):
        return [x - self.mean_ for x in xs]

c = Centerer()
print(c.fit([2, 4]).transform([5]))

















# bank.print_details()
# bank.print_bank_details()
# bank2.print_details()
# bank2.print_bank_details()

# user_1 = User('Abhishek',0)
# user_2 = User('Yash',0) 
# user_3 = User('Kavita',0) 
# user_4 = User('Harshit',0)


# user_1.update_counter()
# user_2.update_counter()
# user_3.update_counter()
# user_4.update_counter()

# user_1.print_counter()
# user_2.print_counter()
# user_3.print_counter()
# user_4.print_counter()