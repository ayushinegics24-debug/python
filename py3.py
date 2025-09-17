class car:
    def __init__(self,name='',year=0,price=0,fuel=0):
        self.name=name
        self.year=year
        self.price=price
        self.fuel=fuel
    def read(self):
        self.name=input("name")
        self.year=int(input("year"))
        self.price=int(input("price"))
        self.fuel=int(input("fuel"))
    def dep(self):
        self.sv=int(input("sv"))
        d= (self.price-self.sv)/self.year
        print(d)
    def display(self):
        print(self.name)
        print(self.year)
        print(self.fuel)
c1=car()
c1.read()
c1.dep()
c1.display()
                 
