class Vehicle:
    def __init__(self, model, rental_rate):
        self.model = model
        self.rental_rate = rental_rate

    def calculate_rental(self, days):
        return self.rental_rate * days


class Car(Vehicle):
    def calculate_rental(self, days):
        return super().calculate_rental(days) + 500   # extra charge


class Bike(Vehicle):
    def calculate_rental(self, days):
        return super().calculate_rental(days)


class Truck(Vehicle):
    def calculate_rental(self, days):
        return super().calculate_rental(days) + 1000  # heavy charge


# Example
v1 = Car("Sedan", 1000)
v2 = Bike("Yamaha", 300)
v3 = Truck("Tata", 2000)

print("Car Rent:", v1.calculate_rental(3))
print("Bike Rent:", v2.calculate_rental(3))
print("Truck Rent:", v3.calculate_rental(3))