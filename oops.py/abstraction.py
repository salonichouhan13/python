class Car:
    def __init__(self):
        self.acc = False
        self.brk = False
        self.clutch = False
    def start(self):
        self.acc = True
        self.clutch = True
        print("car start..")

car1 = Car()
car1.start()


class Account:
    def __init__(self,bal,acc):
        self.balance = bal
        self.account_no = acc

    def debit(self,ammount):
        self.balance -= ammount
        print("Rs.",ammount,"was debited")
        print("total balance" ,self.get_balance())

    def credit(self,ammount):
        self.balance  += ammount
        print("Rs.",ammount,"is credited")
        print("total balance",self.get_balance())

    def get_balance(self):
        return self.balance
    
acc1 = Account(100000,234567)
acc1.debit(500)
acc1.credit(40000)


