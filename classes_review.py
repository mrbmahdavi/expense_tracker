
class Animal:
    def __init__(self, name, age, health, sex):
        self.name = name
        self.age = age
        self.health = health
        self.sex = sex

    def see_status(self):
        print(f'\nAnimals name: {self.name}')
        print(f"Animals sex: {self.sex}")
        print(f"Animals age: {self.age}")
        return f"Animal health range(0-10): {self.health}"

class Dog(Animal):

    kind = 'canine' 

    def communicate(self):
        communication_name = 'bark'
        communication = f"{self.name}: {communication_name}"
        return communication
    def scroll(self):
        return f"Dog {self.name} scrolls."
   
class Bird(Animal):
    def communicate(self):
        return f"{self.name}: Chick Chick!"
    def fly(self, distance):
        return f"{self.name} flew {distance} km!"
    
class Canary(Bird):
    def communicate(self):
        return f"{self.name}: *sings song*"

class GuardDog(Dog):
    def __init__(self, name, age, health, sex, power):
        super().__init__(name, age, health, sex)
        self.power = power
    def see_power(self):
        return f"The dogs power is: {self.power}"
    def scroll(self):
        parent_message = super().scroll()
        return parent_message + 'and Barks at the same time!'

    
dog_1 = Dog(name='Barky', age= 99, health = 0.90, sex= 'Male')
dog_2 = Dog(name='Max', age= 5, health = 0.20, sex= 'Male')
kaftar_1 = Bird(name='kabootar', age= 1000, health= 0.001, sex='Unknown')
canary_1 = Canary(name='ghanariii', age= 0.5, health= 100, sex='Female')
guarddog_1 = GuardDog(name='Barky', age= 99, health = 0.90, sex= 'Male', power= 101)    

print(guarddog_1.see_power())
print(guarddog_1.scroll())
print(canary_1.communicate())
print(canary_1.fly(distance= 100))
print(kaftar_1.fly(distance=55))
print(kaftar_1.communicate())
print(dog_1.name)
print(dog_1.see_status())
print(dog_2.see_status())
print(dog_1.communicate())
print(kaftar_1.communicate())