#  Encapsulation  i.e.   wrapping the data and function is a single unit(obj)


# given the balance and account no. then find the credit ,debit, current balance.

class account:
    def __init__(self,bal,acc_no):
        self.bal=bal
        self.acc_no=acc_no

    def cradit(self,amount):
        self.bal +=amount
        print("hello customar , your credit balance is : ",amount)
    
    def debit(self,amount):
        self.bal -=amount
        print("hello customar , your debit balance is : ",amount)
    
    def getbal(self):
        return print("hello customar , your current balance is : ",self.bal)
    
obj=account(50000,12345)  # single obj
obj.cradit(55000)

obj.debit(5000)
obj.getbal()