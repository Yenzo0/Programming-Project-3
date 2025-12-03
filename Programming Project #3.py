#Assignment:Programming Project #3
#Name:Hugo Pires Almeida

# 20 seats total
seats = [False] * 20   # False = open, True = taken

FIRST_CLASS = range(1, 5)   # Seats 1–4
EMERGENCY = range(9, 13)    # Seats 9–12
FEE = 75


def show_seats():
    print("\nSeat Map (O = open, X = taken)") #different conditions depending on if the seat is available
    for i in range(20):
        mark = "X" if seats[i] else "O"
        print(f"{i+1}:{mark}", end="  ")
    print("\n")


def buy_seat(num):
    #checking if valid
    if not (1 <= num <= 20):
        print("That seat doesn't exist.")
        return

    #checking if already taken
    if seats[num - 1]:
        print("That seat is already taken.")
        return

    #first class
    if num in FIRST_CLASS:
        print("This is a FIRST CLASS seat.")
        print(f"There's a ${FEE} fee for this one.")
        agree = input("Is that okay?? (yes/no): ").lower()
        if agree != "yes":
            print("Got it, not buying the seat.")
            return

    #emergency seat
    if num in EMERGENCY:
        print("This seat is in the EMERGENCY ROW.")
        agree = input("Can you assist in case of an emergency? (yes/no): ").lower()
        if agree != "yes":
            print("You have to agree to sit here.")
            return

    #purchase the seat
    seats[num - 1] = True
    print(f"Seat {num} is yours!")


print("Welcome! Let's get you a seat on the plane.")

while True:
    show_seats()
    choice = input("Pick a seat number (1–20), or type 'exit' to stop: ").lower()

    if choice == "exit":
        print("Thanks for choosing our airline.")
        break

    if choice.isdigit():
        buy_seat(int(choice))
    else:
        print("Please enter a number or 'exit'.")