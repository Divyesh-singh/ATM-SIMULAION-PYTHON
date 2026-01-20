import turtle
from datetime import datetime
import os

# ---------------- FILE HANDLING ----------------

def load_history(card_code):
    try:
        with open(f"history_{card_code}.txt", "r", encoding="utf-8") as f:
            return f.readlines()
    except FileNotFoundError:
        return []

def save_history(card_code, record):
    with open(f"history_{card_code}.txt", "a", encoding="utf-8") as f:
        f.write(record + "\n")

def load_balance(card_code, default):
    if os.path.exists(f"balance_{card_code}.txt"):
        with open(f"balance_{card_code}.txt", "r") as f:
            return int(f.read())
    return default

def save_balance(card_code, balance):
    with open(f"balance_{card_code}.txt", "w") as f:
        f.write(str(balance))

# ---------------- TURTLE FEEDBACK ----------------

def show_mark(color, symbol):
    screen = turtle.Screen()
    screen.title("ATM Transaction Status")
    screen.setup(width=400, height=400)

    t = turtle.Turtle()
    t.hideturtle()
    t.speed(0)
    t.pensize(6)
    t.color(color)

    # Circle
    t.penup()
    t.goto(0, -70)
    t.pendown()
    t.circle(70)

    # Symbol
    if symbol == "tick":
        t.penup()
        t.goto(-35, 0)
        t.pendown()
        t.setheading(-45)
        t.forward(35)
        t.setheading(45)
        t.forward(70)
    elif symbol == "cross":
        t.penup()
        t.goto(-35, 35)
        t.pendown()
        t.goto(35, -35)
        t.penup()
        t.goto(-35, -35)
        t.pendown()
        t.goto(35, 35)

    # Message
    t.penup()
    t.goto(0, -120)
    t.write(
        "TRANSACTION SUCCESSFUL" if color == "green" else "TRANSACTION FAILED",
        align="center",
        font=("Arial", 14, "bold")
    )

    # Auto-close after 15 seconds
    screen.ontimer(screen.bye, 15000)
    screen.mainloop()

# ---------------- CARD DATABASE ----------------

cards = {
    "111111": {
        "bank": "SBI",
        "name": "Rahul Sharma",
        "age": 21,
        "dob": "12-04-2003",
        "network": "VISA",
        "expiry": "08/27",
        "pin": "8544",
        "balance": 20000
    },
    "222222": {
        "bank": "HDFC",
        "name": "Aman Verma",
        "age": 22,
        "dob": "25-06-2002",
        "network": "MASTER",
        "expiry": "11/26",
        "pin": "1006",
        "balance": 15000
    },
    "333333": {
        "bank": "ICICI",
        "name": "Rohit Singh",
        "age": 20,
        "dob": "18-01-2004",
        "network": "VISA",
        "expiry": "05/28",
        "pin": "1134",
        "balance": 30000
    },
    "444444": {
        "bank": "AXIS",
        "name": "Kunal Mehta",
        "age": 23,
        "dob": "30-09-2001",
        "network": "MASTER",
        "expiry": "02/26",
        "pin": "8531",
        "balance": 10000
    }
}

# ---------------- MAIN PROGRAM ----------------

card_code = input("Enter 6-digit card code: ")

if card_code not in cards:
    print("Invalid card code")
    exit()

card = cards[card_code]
card["balance"] = load_balance(card_code, card["balance"])
card["history"] = load_history(card_code)

print("""
1. View Card Details
2. Check Balance
3. Deposit
4. Withdraw
5. Transaction History
""")

choice = input("Enter your choice: ")

# ---------------- OPTIONS ----------------

if choice == "1":
    print("\n--- CARD DETAILS ---")
    print("Card Holder:", card["name"])
    print("Age:", card["age"])
    print("DOB:", card["dob"])
    print("Bank:", card["bank"])
    print("Network:", card["network"])
    print("Expiry:", card["expiry"])
    print("Card Code:", card_code)

elif choice == "2":
    print("Balance: ₹", card["balance"])

elif choice in ["3", "4"]:
    amount = int(input("Enter amount: "))
    pin = input("Enter PIN: ")

    if pin != card["pin"]:
        print("Incorrect PIN")         
        show_mark("red", "cross")      
        exit()

    if choice == "4" and amount > card["balance"]:
        print("Insufficient balance")  
        show_mark("red", "cross")      
        exit()

    if choice == "3":
        card["balance"] += amount
        action = "Deposited"
    else:
        card["balance"] -= amount
        action = "Withdrawn"

    save_balance(card_code, card["balance"])
    record = f"{datetime.now()} | {action} ₹{amount}"
    save_history(card_code, record)

    print("Transaction Successful")     
    show_mark("green", "tick")         

elif choice == "5":
    print("\n--- TRANSACTION HISTORY ---")
    if not card["history"]:
        print("No transactions yet")
    else:
        for h in card["history"]:
            print(h.strip())

else:
    print("Invalid option")
