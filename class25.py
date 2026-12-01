from abc import ABC,abstractmethod

class A(ABC):
    @abstractmethod
    def a(self):
        pass
class B(A):
    def a(self):
        print("chlid class")
obj=B()
obj.a()

class Bank(ABC):
    @abstractmethod
    def debit(self):
        pass
    @abstractmethod
    def credit(self):
        pass
    
    def show(self):
        print("data abstraction")

class SBI(Bank):
    def debit(self):
        print("amount debited your account")

    def credit(self):
        print("amount credited your acouunt")

obj=SBI()
obj.debit()
obj.credit()
obj.show()