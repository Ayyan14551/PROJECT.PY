class vehicle:
    def __init__(self,name,milage,capicity):
        self.name=name
        self.milage=milage
        self.capicity=capicity
    def fare(self):
        return self.capicity*100
class bus(vehicle):
    def fare(self):

     amount = super().fare()

     amount += amount * 10 / 100

     return amount
school_bus = bus("school volvo",180,12)
print("total bus fare",school_bus.fare())
