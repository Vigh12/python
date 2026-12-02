class vehicle:
    def vehicle_info(self):
        print("Inside vehicle class")

class car(vehicle):
    def car_info(self):
        print("Inside car clASS")
class sportscar(car):
    def sportscar_info(self):
        print("Inside sportscar class")

s_car=sportscar()

s_car.vehicle_info()
s_car.car_info