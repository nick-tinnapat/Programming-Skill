import copy

class CarPrototype:
    def __init__(self, brand, model, color, features):
        self.brand = brand
        self.model = model
        self.color = color
        self.features = features
    
    def clone(self):
        return copy.deepcopy(self)

    def __str__(self):
        return f"Car: {self.brand} {self.model}, Color: {self.color}, Features: {self.features}"

prototype_car = CarPrototype("Toyota", "Camry", "Black", ["GPS", "Airbags"])

car1 = prototype_car.clone()
car1.color = "Red"
car1.features.append("Sunroof")

car2 = prototype_car.clone()
car2.color = "Blue"

print(prototype_car)  
print(car1)            
print(car2)            