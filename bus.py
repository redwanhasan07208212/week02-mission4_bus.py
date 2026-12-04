print(f"The root for the road is Dhaka to Chittagong\n")
total_seat = 40
ticket_price = 800
student_discount = 0.2
child_discount = 0.5
sum = 0
ticket_sell = 0

while True:
    print(f"Choice 1: Buy Ticket")
    print(f"Choice 2: See Available Seats")
    print(f"Choice 3: Today's Account ")
    print(f"Choice 4: Exit the counter")

    choice = int(input("Enter your choice: "))
    if choice ==1:
        ticket = input("Enter number of tickets you want to buy: ")
        if not ticket.isdigit() or int(ticket) <= 0:
            print("Invalid input. Please enter a positive integer.")
            continue
        ticket = int(ticket)
        if ticket > total_seat:
            print(f"Sorry, only {total_seat} seats are available.")
            continue
        ticket_type = input("Enter ticket type (student/child/adult): ").lower()
        if ticket_type not in ["student", "child", "adult"]:
            print("Invalid ticket type. Please enter 'student', 'child', or 'adult'.")
            continue
        total_price = ticket * ticket_price
        if ticket_type == "student":
            total_price = total_price - (total_price * student_discount)
        elif ticket_type == 'student' and ticket >=5:
            total_price = total_price - (total_price * student_discount) - 100
        elif ticket_type == "child":
            total_price = total_price - (total_price * child_discount)
        elif ticket_type == "adult" and ticket >= 5:
            total_price = total_price - 100
        print(f"Total price for {ticket} {ticket_type} ticket(s): {total_price} BDT")
        total_seat = total_seat - ticket
        ticket_sell = ticket_sell + ticket
        sum = sum + total_price
    elif choice == 2:
        print(f"Available seats: {total_seat}")
    elif choice == 3:
        print(f"Total tickets sold: {ticket_sell}")
        print(f"Today's total account: {sum} BDT")
    elif choice == 4:
        print("Exiting the counter. Thank you!")
        break
    else:
        print("Invalid choice. Please try again.")  