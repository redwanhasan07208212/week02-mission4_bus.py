print("রুট: ঢাকা থেকে চট্টগ্রাম\n")
total_seat = 40
ticket_price = 800
student_discount = 0.2
child_discount = 0.5
extra_discount = 100
total_income = 0
ticket_sell = 0

while True:
    print("অপশন 1: টিকিট কিনুন")
    print("অপশন 2: খালি সিট দেখুন")
    print("অপশন 3: আজকের হিসাব")
    print("অপশন 4: কাউন্টার থেকে বের হন")

    choice = input("আপনার অপশন লিখুন: ").strip()

    if choice == "1":
        if total_seat == 0:
            print("হাউসফুল! 🎉")
            continue

        ticket = input("কয়টি টিকিট কিনতে চান? ")
        if not ticket.isdigit() or int(ticket) <= 0:
            print("ভুল ইনপুট। অনুগ্রহ করে একটি ধনাত্মক পূর্ণসংখ্যা দিন।")
            continue
        ticket = int(ticket)

        if ticket > total_seat:
            print(f"দুঃখিত, মাত্র {total_seat}টা সিট বাকি।")
            continue

        ticket_type = input("টিকিটের ধরন লিখুন (student/child/adult): ").strip().lower()
        if ticket_type not in ["student", "child", "adult"]:
            print("ভুল টিকিটের ধরন। অনুগ্রহ করে 'student', 'child' অথবা 'adult' লিখুন।")
            continue

        total_price = ticket * ticket_price
        if ticket_type == "student":
            total_price = total_price - (total_price * student_discount)
        elif ticket_type == "child":
            total_price = total_price - (total_price * child_discount)

        if ticket >= 5:
            total_price = total_price - extra_discount

        print(f"{ticket}টি {ticket_type} টিকিটের মোট দাম: ৳{total_price:.0f}")

        total_seat = total_seat - ticket
        ticket_sell = ticket_sell + ticket
        total_income = total_income + total_price

        if total_seat == 0:
            print("হাউসফুল! 🎉")

    elif choice == "2":
        print(f"খালি সিট: {total_seat}টি")

    elif choice == "3":
        print(f"মোট বিক্রি হওয়া টিকিট: {ticket_sell}টি")
        print(f"আজকের মোট আয়: ৳{total_income:.0f}")

    elif choice == "4":
        print("--- শেষ হিসাব ---")
        print(f"মোট বিক্রি হওয়া টিকিট: {ticket_sell}টি")
        print(f"আজকের মোট আয়: ৳{total_income:.0f}")
        print("কাউন্টার বন্ধ হচ্ছে। ধন্যবাদ!")
        break

    else:
        print("সঠিক অপশন দিন।")