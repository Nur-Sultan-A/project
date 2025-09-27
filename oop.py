# class Persоn:
#     def __init__(self, age=0):
#         self.__age = 0
#         self.proverka(age)
#
#     @property
#     def age(self):
#         return self.__age
#
#     def proverka(self, age):
#         if age < 0:
#             print('ne pravilno')
#         else:
#             self.__age = age
#
# p = Persоn()
# p.proverka(25)
# print(p.age)
# p.proverka(-5)
# print(p.age)

#2
# class Animal:
#     def speak(self):
#         print('i am an animal')
#
# class Dog(Animal):
#     def speak(self):
#         print('Woof')
#
# class Cat(Animal):
#     def speak(self):
#         print('Meow')
#
#
#
# animal = Dog()
# animal1 = Cat()
# animal.speak()
# animal1.speak()

#3
# class Vehicle:
#     def __init__(self,  model):
#         self.model = model
#
#     def move(self):
#         print('vehicle moved')
#
# class Car(Vehicle):
#     def move(self):
#         print('car is moving')
#
# class Bycicle(Vehicle):
#     def move(self):
#         print('bicycle moved')
#
# def move(vehicle):
#     vehicle.move()
#
# car = Car('bmw')
# print(move(car))

#4
