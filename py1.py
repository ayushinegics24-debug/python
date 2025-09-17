class students:
    def __init__(self,name='',Roll=0,marks1=0, marks2=0,marks3=0):
        self.name=name
        self.Roll= Roll
        self.marks1=marks1
        self.marks2=marks2
        self.marks3=marks3
    def read(self):
        self.name=input("name")
        self.Roll=int(input("roll"))
        self.marks1=int(input("m1"))
        self.marks2=int(input("m2"))
        self.marks3= int(input("m3"))
    def display(self):
        print(self.name)
        print(self.Roll)
        print(self.marks1)
        print(self.marks2)
        print(self.marks3)
    def total(self):
        t= self.marks1+self.marks2+self.marks3
        print(t)
s1=students()
s1.read()
s1.display()
s1.total()

        
