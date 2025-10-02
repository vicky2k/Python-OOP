class Animal:
    def move(self):
        print("The animal moves in its own way.")

class Bird(Animal):
    def move(self):
        print("The bird flies in the sky.")

class Vehicle:
    def move(self):
        print("The vehicle drives on the road.")

# Demonstrating polymorphism
def show_movement(entity):
    entity.move()

if __name__ == "__main__":
    entities = [Animal(), Bird(), Vehicle()]
    for e in entities:
        show_movement(e)