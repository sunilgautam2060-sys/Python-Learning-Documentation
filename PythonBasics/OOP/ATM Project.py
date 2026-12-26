class atm:

    def __init__(self):
        self.__pin=None
        self.__balance=None

    def create_pin(self,pin):
        if isinstance(pin,int):
            self.__pin=pin

    def set_balance(self,balance):
        if isinstance(balance,(int,float)) and balance>=0:
            self.__balance=balance

    def change_pin(self,old_pin,new_pin):
        if old_pin==self.__pin:
            if isinstance(new_pin,int):
                self.__pin=new_pin
                return True
        return False

    def deposit(self,pin,amount):
        if pin==self.__pin:
            if isinstance(amount,(int,float)) and amount>0:
                self.__balance=self.__balance+amount
                return True
        return False

    def withdraw(self,pin,amount):
        if pin==self.__pin:
            if isinstance(amount,(int,float)) and amount>0 and amount<=self.__balance:
                self.__balance=self.__balance-amount
                return True
        return False

    def get_balance(self,pin):
        if pin==self.__pin:
            return self.__balance
        return None

    def __str__(self):
        return "ATM(pin={}, balance={})".format(self.__pin,self.__balance)


a1=atm()
a1.create_pin(1234)
a1.set_balance(1000)
print(a1)
print("balance =",a1.get_balance(1234))
a1.deposit(1234,500)
print("after deposit balance =",a1.get_balance(1234))
a1.withdraw(1234,200)
print("after withdraw balance =",a1.get_balance(1234))
a1.change_pin(1234,5678)
print("after change pin =",a1)
print("balance with new pin =",a1.get_balance(5678))
