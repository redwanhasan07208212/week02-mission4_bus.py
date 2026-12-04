print("রুট: ঢাকা থেকে চট্টগ্রাম\n")
total_seat = 40
ticket_price = 800
student_discount = 0.2
child_discount = 0.5
sum = 0
ticket_sell = 0

while True:
    print("অপশন 1: টিকিট কিনুন")
    print("অপশন 2: খালি সিট দেখুন")
    print("অপশন 3: আজকের হিসাব")
    print("অপশন 4: কাউন্টার থেকে বের হন")

    choice = int(input("আপনার অপশন লিখুন: "))
    if choice == 1:
        ticket = input("কয়টি টিকিট কিনতে চান? ")
        if not ticket.isdigit() or int(ticket) <= 0:
            print("ভুল ইনপুট। অনুগ্রহ করে একটি ধনাত্মক পূর্ণসংখ্যা দিন।")
            continue
        ticket = int(ticket)
        if ticket > total_seat:
            print(f"দুঃখিত, মাত্র {total_seat}টি সিট খালি আছে।")
            continue
        ticket_type = input("টিকিটের ধরন লিখুন (student/child/adult): ").lower()
        if ticket_type not in ["student", "child", "adult"]:
            print("ভুল টিকিটের ধরন। অনুগ্রহ করে 'student', 'child' অথবা 'adult' লিখুন।")
            continue
        total_price = ticket * ticket_price
        if ticket_type == "student":
            total_price = total_price - (total_price * student_discount)
        elif ticket_type == 'student' and ticket >= 5:
            total_price = total_price - (total_price * student_discount) - 100
        elif ticket_type == "child":
            total_price = total_price - (total_price * child_discount)
        elif ticket_type == "adult" and ticket >= 5:
            total_price = total_price - 100
        print(f"{ticket}টি {ticket_type} টিকিটের মোট দাম: {total_price} টাকা")
        total_seat = total_seat - ticket
        ticket_sell = ticket_sell + ticket
        sum = sum + total_price
    elif choice == 2:
        print(f"খালি সিট: {total_seat}টি")
    elif choice == 3:
        print(f"মোট বিক্রি হওয়া টিকিট: {ticket_sell}টি")
        print(f"আজকের মোট আয়: {sum} টাকা")
    elif choice == 4:
        print("কাউন্টার বন্ধ হচ্ছে। ধন্যবাদ!")
        break
    else:
        print("ভুল অপশন। আবার চেষ্টা করুন।")