# 🚌 Bus Reservation System (Python OOP)

##  Project Description
This project is a **console-based Bus Reservation System** developed using **Python** and **Object-Oriented Programming (OOP)** principles.  
It simulates a basic ticket booking system where users can search for buses, view available seats, book tickets, and check their bookings.

The system is designed as a **Low-Level Design (LLD)** practice project to understand how real-world systems like booking platforms are structured.

---

##  Objectives
- Understand and apply OOP concepts in a real-world scenario  
- Build a structured system using classes and objects  
- Simulate a booking workflow (search → select → pay → book)  
- Practice basic system design logic  

---

##  Concepts Used
- Classes and Objects  
- Encapsulation  
- List Comprehension  
- Basic CLI (Command Line Interface)  
- Simple state management (in-memory storage)  

---

## System Design

### 🔹 Classes Overview

#### 1. User
Represents a user in the system.
- `user_id`
- `name`

---

#### 2. Seat
Represents a seat inside a bus.
- `seat_number`
- `is_booked` (Boolean)

---

#### 3. Bus
Represents a bus and its route.
- `bus_id`
- `source`
- `destination`
- `seats` (list of Seat objects)

**Methods:**
- `available_seats()` → returns list of unbooked seats

---

#### 4. Booking
Stores booking details.
- `booking_id`
- `user`
- `bus`
- `seat`

---

#### 5. ReservationSystem
Main controller handling all operations.

**Attributes:**
- `buses`
- `bookings`
- `booking_counter`

**Methods:**
- `add_bus(bus)` → add new bus  
- `search_bus(source, destination)` → find buses  
- `fare(amount)` → simulate payment  
- `book_seat(user, bus, seat_number)` → book seat  

---

##  Features
- Search buses by route  
- Display available seats  
   Book a seat  
   Simple payment validation (₹100 fixed fare)  
-  View user booking history  
-  Prevent booking already reserved seats  

---

## How to Run

### Step 1: Install Python
Make sure Python is installed (version 3.x)

### Step 2: Save the file
Save your code as:app.py
### Step 3: Run the program
```bash
  python app.py
...

menu Interface

bus route: Chennai,trichi,bangalore

1. Search Bus
2. Book Seat
3. My Bookings
4. Exit


---

example Flow

1. Select Search Bus
2. Enter:
From: Chennai
To: Trichi
3. View available buses
4. Select Book Seat
5. Enter Bus ID
6. Choose seat number
7. Enter fare = 100
8. Booking confirmed

---

Available Routes

Chennai → Trichi

Chennai → Bangalore

Trichi → Bangalore



---

Limitations

Fixed fare (₹100 only)

No database (data lost after program ends)

No authentication system

Limited input validation (invalid seat number may crash)

Single-user simulation



---

 Future Enhancements

Add database (PostgreSQL / SQLite)

Implement login/signup system

Add seat cancellation feature

Dynamic pricing system

Improve error handling

Convert into web app using Flask

Add REST API for scalability



---

 Sample Output

Available seats: [1, 2, 3, 4, 5, 6]
Seat Number: 2
fare 100Rs: 100
paid successfully
Booking successful, Seat 2 booked.


---

 Project Type

Mini Project

Low-Level Design Practice

Beginner-Friendly OOP Project



---

Author

Arun
