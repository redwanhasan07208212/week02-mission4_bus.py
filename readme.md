# 🚌 Bus Ticket Counter (Python)

A command-line bus ticket counter for the **Dhaka → Chittagong** route. It sells tickets with student, child, and extra discounts, keeps track of available seats, and shows the day's sales summary. All messages are in **Bangla**.

> Week 02, Mission 4 of my Python course. A project that combines everything from the week: `while True` menus, input validation, `if / elif` logic, and running totals.

---

## ✨ Features

- 🔁 **Menu loop**: shows the menu again and again until the user exits
- 🎟️ **Ticket sales** with student, child, and adult pricing
- 💸 **Extra discount**: extra ৳100 off when buying 5 or more tickets
- 💺 **Seat tracking**: never sells more tickets than the seats left
- 🎉 **Housefull message** when all seats are sold
- 📊 **Daily account**: tickets sold and total income so far
- 🛡️ **Input validation**: invalid menu choices, ticket counts like `abc` or `-2`, and unknown ticket types never crash the program

---

## 📋 Bus Information

| Item             | Value                                           |
| ---------------- | ----------------------------------------------- |
| Route            | Dhaka → Chittagong                              |
| Total seats      | 40                                              |
| Fare             | ৳800 per ticket                                 |
| Student discount | 20%                                             |
| Child discount   | 50%                                             |
| extra discount   | extra ৳100 off for 5 or more tickets (any type) |

---

## 🚀 How to Run

**Requirements:** Python 3.6 or higher.

```bash
# 1. Clone the repository
git clone https://github.com/redwanhasan07208212/week02-mission4_bus.py.git
cd week02-mission4_bus.py

# 2. Run the program
python3 bus.py
```

---

## 🕹️ Menu Options

|    Option     | What it does                                                                                                         |
| :-----------: | -------------------------------------------------------------------------------------------------------------------- |
|      `1`      | Buy tickets: asks for the number of tickets and the type (`student` / `child` / `adult`), then shows the total price |
|      `2`      | Shows how many seats are still available                                                                             |
|      `3`      | Shows tickets sold and total income so far                                                                           |
|      `4`      | Shows the final account and exits the program                                                                        |
| anything else | Shows "সঠিক অপশন দিন।" and the menu appears again                                                                    |

---

## 🧠 How the Price Is Calculated

```
total = tickets × 800

student → total − 20% of total
child   → total − 50% of total
adult   → no type discount

5 or more tickets (any type) → total − 100
```

**Example:** 5 adult tickets
`5 × 800 = 4000`, then `4000 − 100 = ` **৳3900**

**Example:** 3 student tickets
`3 × 800 = 2400`, then `2400 − 20% = ` **৳1920**

### Order of checks when buying

1. Housefull? → show the message and go back to the menu
2. Ticket count is a positive whole number? → otherwise ask again
3. Enough seats left? → otherwise show how many are left
4. Valid ticket type? → otherwise ask again
5. Calculate the price, update seats, tickets sold, and income

---

## 🧪 Test Cases

Run these in order. Each step depends on the one before it.

|  #  | Action                | Expected result                |
| :-: | --------------------- | ------------------------------ |
|  1  | Buy 3 student tickets | ৳1920                          |
|  2  | Buy 38 tickets        | "দুঃখিত, মাত্র 37টা সিট বাকি।" |
|  3  | Buy 5 adult tickets   | ৳3900 (৳4000 − ৳100)           |
|  4  | See available seats   | 32                             |
|  5  | Today's account       | 8 tickets, ৳5820               |
|  6  | Enter `9` in the menu | "সঠিক অপশন দিন।"               |

### Bonus: input validation

| Input                    | Expected                        |
| ------------------------ | ------------------------------- |
| Ticket count `abc`       | Error message, no crash         |
| Ticket count `-2` or `0` | Error message, no crash         |
| Ticket type `teacher`    | Error message, back to the menu |
| Menu choice `abc`        | "সঠিক অপশন দিন।", no crash      |

---

## 🖥️ Sample Run

```
রুট: ঢাকা থেকে চট্টগ্রাম

অপশন 1: টিকিট কিনুন
অপশন 2: খালি সিট দেখুন
অপশন 3: আজকের হিসাব
অপশন 4: কাউন্টার থেকে বের হন
আপনার অপশন লিখুন: 1
কয়টি টিকিট কিনতে চান? 3
টিকিটের ধরন লিখুন (student/child/adult): student
3টি student টিকিটের মোট দাম: ৳1920
...
আপনার অপশন লিখুন: 3
মোট বিক্রি হওয়া টিকিট: 8টি
আজকের মোট আয়: ৳5820
...
আপনার অপশন লিখুন: 4
--- শেষ হিসাব ---
মোট বিক্রি হওয়া টিকিট: 8টি
আজকের মোট আয়: ৳5820
কাউন্টার বন্ধ হচ্ছে। ধন্যবাদ!
```

---

## 📚 Concepts Practiced

- `while True` loops with `break` and `continue`
- `if / elif / else` chains
- Input validation with `.isdigit()`
- Running totals (seats, tickets sold, income)
- Discount and price calculation
- f-strings and number formatting (`:.0f`)

---

## 🔮 Possible Improvements

- Mixed bookings (for example 2 students and 1 adult in one purchase)
- Seat numbers and seat selection
- Save daily sales to a file
- Support more routes with different fares

---

## 👤 Author

**Redwan Hasan**
Frontend developer based in Dhaka, Bangladesh
[GitHub](https://github.com/redwanhasan07208212)
