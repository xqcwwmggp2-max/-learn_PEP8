class Animal:
    def __init__(self, name, age, weight):
        self.name = name
        self.age = age
        self.weight = weight

    def eat(self, food):
        self.weight += food
        return self.weight

    def info(self):
        print (f"Self {self.name}, {self.age}, {self.weight}")

class Cat(Animal):
    def __init__(self, name, age, weight, breed):
        super().__init__(name, age, weight)
        self.breed = breed
    def bark(self):
        print(f"{self.name} ({self.age}) is a {self.breed} cat.")