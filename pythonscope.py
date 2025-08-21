
class Dog:
    def __init__(self, breed, name):
        self.breed = breed
        self.name = name


    def __str__(self):
        return f"{self.name} is a {self.breed}"

mydog = Dog(breed="Lab", name="GermanShepard")
otherdog = Dog(breed="Husky", name="Bulky")

print(mydog)     
print(otherdog)  


