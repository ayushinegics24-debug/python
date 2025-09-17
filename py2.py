class bankaccount:
    def __init__(self,name='',balance=0):
        self.name= name
        self.balance= balance
    def read(self):
        self.name= input("name")
        self.balance= int(input("balance"))
    def deposit(self):
        self.deposit=int(input("deposit"))
    def withdraw(self):
        self.withdraw =int(input("withdraw"))
    def cbalance(self):
        b= self.balance+self.deposit-self.withdraw
        print(b)
b1=bankaccount()
b1.read()
b1.deposit()
b1.withdraw()
b1.cbalance()
        
        
