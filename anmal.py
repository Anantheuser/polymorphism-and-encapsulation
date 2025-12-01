class Cat:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def info(self): 
        print(f"Cat Name: {self.name}, Age: {self.age}")
    def sound(self):
        print("Meow!")

class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def info(self):
        print(f"Dog Name: {self.name}, Age: {self.age}")
    def sound(self):
        print("Woof!")

cat1 = Cat("Toto", 4)
dog1 = Dog("Taco", 6)

for animal in (cat1, dog1):
    animal.sound()
    animal.info()