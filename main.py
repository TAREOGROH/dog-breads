class Dog:
    animal = "Dog"

    def __init__(self, breed, colour):
        self.breed = breed
        self.colour = colour

dog1 = Dog("German Shepherd", "Black and Tan")
dog2 = Dog("Bulldog", "White")

print(f"Animal: {dog1.animal}, Breed: {dog1.breed}, Colour: {dog1.colour}")
print(f"Animal: {dog2.animal}, Breed: {dog2.breed}, Colour: {dog2.colour}")
