class User:
    def __init__(self, user_id, name):
        self.user_id = user_id
        self.name = name 
    
class Seat:
    def __init__(self, seat_number):
        self.seat_number = seat_number
        self.is_booked = False


class Bus:
    def __init__(self, bus_id, source, destination, total_seats):
        self.bus_id = bus_id
        self.source = source
        self.destination = destination
        self.seats = [Seat(i+1) for i in range(total_seats)]

    def available_seats(self):
        return [seat.seat_number for seat in self.seats if not seat.is_booked]


class Booking:
    def __init__(self, booking_id, user, bus, seat):
        self.booking_id = booking_id
        self.user = user
        self.bus = bus
        self.seat = seat


class ReservationSystem:
    def __init__(self):
        self.buses = []
        self.bookings = []
        self.booking_counter = 1

    def add_bus(self, bus):
        self.buses.append(bus)

    def search_bus(self, source, destination):
        return [bus for bus in self.buses 
                if bus.source == source and bus.destination == destination]
    
    def fare(self,d):
        self.d=d
        if d==100:
            print("paid successfully ")
        else:
            print("payment failed")
            return  False
        return True

    def book_seat(self, user, bus, seat_number):
        seat = bus.seats[seat_number - 1]

        if seat.is_booked:
            print("Seat already booke")
            return None

        seat.is_booked = True
        booking = Booking(self.booking_counter, user, bus, seat)
        self.bookings.append(booking)
        self.booking_counter += 1

        print(f"Booking successful,Seat {seat_number} booked.")
        return booking


system = ReservationSystem()

system.add_bus(Bus("B1", "Chennai", "trichi",6))
system.add_bus(Bus("B2", "Chennai", "bangalore",6))
system.add_bus(Bus("B3", "trichi", "bangalore", 6))

user = User("1", "arun")

while True:
    print("\n bus route: Chennai,trichi,bangalore")
    print("1. Search Bus")
    print("2. Book Seat")
    print("3. My Bookings")
    print("4. Exit")
    ch = input("Choice: ")

    if ch == "1":
        s = input("From: ")
        d = input("To  : ")
        results = system.search_bus(s, d)
        if not results:
            print("No buses found.")
        for b in results:
            print(f"Bus {b.bus_id} | {b.source} -> {b.destination} | Available: {b.show_available_seats()}")

    elif ch == "2":
        bus_id = input("Bus ID     : ")
        bus = next((b for b in system.buses if b.bus_id == bus_id), None)
        if not bus:
            print("Bus not found.")
            continue
        print("Available seats:", bus.available_seats())
        seat_no = int(input("Seat Number: "))
        pay=int(input(" fare 100Rs:(enter the amount):"))
        system.fare(pay)
        system.book_seat(user, bus, seat_no)

    elif ch == "3":
        my = [b for b in system.bookings if b.user.user_id == user.user_id]
        if not my:
            print("No bookings.")
        for b in my:
            print(f"Booking {b.booking_id} | Bus {b.bus.bus_id} | Seat {b.seat.seat_number}| fare {"100"}")

    elif ch == "4":
        print("bye")
        break