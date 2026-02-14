class ParkingSport:
    lot_name = "City Center Parking"
    max_vehicles = 3
    total_spots = 0
    def __init__(self, spot_number, level):
        self.spot_number = spot_number
        self.level = level
        self.vehicles = []
        ParkingSport.total_spots += 1
    def park_vehicle(self, plate):
        if len(self.vehicles) < ParkingSport.max_vehicles:
            self.vehicles.append(plate)
            print(f"Parked vehicle {plate} at Spot {self.spot_number}")
        else:
            print("Spot is full")  
    def remove_vehicle(self, plate):
        if plate in self.vehicles:
            self.vehicles.remove(plate)
            print(f"Removed vehicle {plate} from Spot {self.spot_number}")  
        else:
            print("Vehicle not found")  
    def display_spot(self):
        print(f"Spot {self.spot_number} on Level {self.level} at {self.lot_name}")
    
spot = ParkingSport(42, "B2")

spot.display_spot()
spot.park_vehicle("AA 123")
spot.park_vehicle("BB 456")
spot.park_vehicle("CC 789")
spot.park_vehicle("DD 000")   
spot.remove_vehicle("BB 456")
spot.remove_vehicle("ZZ 999") 

print(f"Total spots: {ParkingSport.total_spots}")