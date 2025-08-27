class Vehicle:
    def __init__(self, capacity):
        self.capacity = capacity

    def fare(self):
        return self.capacity * 100


class Bus(Vehicle):
    def fare(self):
        base_fare = super().fare()
        maintenance_charge = base_fare * 0.1
        return base_fare + maintenance_charge


if __name__ == "__main__":
    bus = Bus(50)
    print("Total Bus fare:", bus.fare())