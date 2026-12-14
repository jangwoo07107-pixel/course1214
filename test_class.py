car = "소나타"
speed = 0

def accel(speed):
    return speed + 10

car_accel = accel(speed)
#print(car_accel)




class Car:
    def __init__(self,name,speed,color):
        self.name = name
        self.speed = speed
        self.color = color

    def accel(self):
        self.speed = self.speed + 20


car1 = Car("소나타",10,"red")
car2 = Car("그랜저",20,"blue")

# print(car1.accel())
# print(car2)

car1.accel()
print(car1.name,car1.speed,car1.color)