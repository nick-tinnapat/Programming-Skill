from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def price(self):
        pass
    
class Car(Vehicle):
    
    def price(self):
        return '$1000'
    
class Bike(Vehicle):
    
     def price(self):
        return '$500'
    

class Store:
    
    def __init__(self, vehicle_type: str = None):
        self.vehicle_type = vehicle_type
        
    def get_vehicle(self):
        if self.vehicle_type == 'car':
            return Car()
        elif self.vehicle_type == 'bike':
            return Bike()
        else:
            raise ValueError('Invalid vehicle type')
        
ins_car = Store('car')
car = ins_car.get_vehicle()
print(car.price())

ins_bike = Store('bike')
bike = ins_bike.get_vehicle()
print(bike.price())