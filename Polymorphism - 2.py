class BMW():
    def Fuel_Type(self):
        print(" BMW - 580 - 595 km")
    def Max_speed(self):
        print("BMW - 250 km/hrs")
class Ferrari():
    def Fuel_Type(self):
        print("Ferrari - 570 - 584 km")
    def Max_speed(self):
        print("Ferrari - 340 km/hrs")

obj_BMW = BMW()
obj_Ferrari = Ferrari()
for car in (obj_BMW, obj_Ferrari):
    car.Fuel_Type()
    car.Max_speed()