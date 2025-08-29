class Dog:
    def move(self):
        print("Running 🐕")

class Fish:
    def move(self):
        print("Swimming 🐟")

class Bird:
    def move(self):
        print("Flying 🐦")
class Snake:
    def move(self):
        print("Slithering 🐍")

# Create a list of different animal objects
animals = [Dog(), Fish(), Bird(), Snake()]

# Call the move method for each animal
for animal in animals:
    animal.move()
