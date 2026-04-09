class Car:
    def __init__(self, brand, model, color, engine, seats):
        self.brand = brand
        self.model = model
        self.color = color
        self.engine = engine
        self.seats = seats

class CarBuilder:
    def __init__(self, brand, model):
        self._brand = brand
        self._model = model
        self._color = "Black"
        self._engine = "V6"
        self._seats = 4

    def set_color(self, color):
        self._color = color
        return self

    def set_engine(self, engine):
        self._engine = engine
        return self

    def set_seats(self, seats):
        self._seats = seats
        return self

    def build(self):
        return Car(self._brand, self._model, self._color, self._engine, self._seats)

car_builder = CarBuilder("Toyota", "Camry")
car = car_builder.set_color("Red").set_engine("V8").set_seats(5).build()
print(car.__dict__)