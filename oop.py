class Dog:
    def __init__(self, name, age, breed):
        self.name = name
        self.age = age
        self.breed = breed

    def birthday(self):
        self.age += 1
        print(f"{self.name} is now {self.age} years old")

    def bark(self):
        print(f"{self.name}, a {self.breed} says woof!")


dog1 = Dog("Rex", 5, "Caucasian")
dog2 = Dog("Bella",4, "German shepherd")

dog1.bark()
dog2.bark()

dog1.birthday()
dog2.birthday()

dog1.birthday()
dog2.birthday()