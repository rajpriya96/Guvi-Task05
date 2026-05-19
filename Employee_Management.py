class Employee:
    def __init__(self, name):
        self.name = name

    def calculate_salary(self):
        pass


class RegularEmployee(Employee):
    def __init__(self, name, salary):
        super().__init__(name)
        self.salary = salary

    def calculate_salary(self):
        return self.salary


class ContractEmployee(Employee):
    def __init__(self, name, hours, rate):
        super().__init__(name)
        self.hours = hours
        self.rate = rate

    def calculate_salary(self):
        return self.hours * self.rate


class Manager(Employee):
    def __init__(self, name, salary, bonus):
        super().__init__(name)
        self.salary = salary
        self.bonus = bonus

    def calculate_salary(self):
        return self.salary + self.bonus


# Example
emp1 = RegularEmployee("John", 30000)
emp2 = ContractEmployee("David", 100, 200)
emp3 = Manager("Alice", 50000, 10000)

print(emp1.name, emp1.calculate_salary())
print(emp2.name, emp2.calculate_salary())
print(emp3.name, emp3.calculate_salary())