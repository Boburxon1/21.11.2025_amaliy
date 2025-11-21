class Employee:
    def init(self, fullname, **kwargs):

        name, lastname = fullname.split()

        self.name = name
        self.lastname = lastname

        for key, value in kwargs.items():
            setattr(self, key, value)


john = Employee("John Doe")
mary = Employee("Mary Major", moash=120000)
richard = Employee("Richard Roe", moash=110000, boy=178)
giancarlo = Employee("Giancarlo Rossi", moash=115000, boy=182, nationality="Italian")

print(john.name)              
print(mary.lastname)          
print(richard.boy)   
print(richard.moash)       
print(giancarlo.nationality)