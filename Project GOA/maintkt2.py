import tkinter as tk
import json
import secrets as secure_random
import os
import math
from datetime import datetime

# მთავარი ფანჯრის შექმნა
root = tk.Tk()
root.title("BANK SYSTEM")
root.geometry("900x650")
root.configure(bg="#0b1120")
root.resizable(False, False)

# ზედა სათაურის დამატება
title = tk.Label(
    root,
    text="BANK SYSTEM",
    font=("Segoe UI", 28, "bold"),
    bg="#0b1120",
    fg="#38bdf8"
)
title.pack(pady=(25, 5))

# ქვესათაურის დამატება
subtitle = tk.Label(
    root,
    text="DIGITAL BANKING",
    font=("Segoe UI", 11),
    bg="#0b1120",
    fg="#94a3b8"
)
subtitle.pack(pady=(0, 20))

# პროგრამის შეტყობინებების გამოსატანი ველი
output = tk.Text(
    root,
    bg="#111c30",
    fg="#f1f5f9",
    font=("Consolas", 13),
    relief="flat",
    padx=20,
    pady=20,
    height=18,
    state="disabled"
)
output.pack(fill="both", expand=True, padx=35, pady=10)

# მომხმარებლის კითხვის საჩვენებელი ადგილი
prompt_label = tk.Label(
    root,
    text="",
    font=("Segoe UI", 12),
    bg="#0b1120",
    fg="#94a3b8"
)
prompt_label.pack(pady=5)

# შეყვანის ველის ჩარჩო
input_frame = tk.Frame(root, bg="#0b1120")
input_frame.pack(fill="x", padx=35, pady=(5, 25))

# მომხმარებლის ტექსტის შესაყვანი ველი
entry = tk.Entry(
    input_frame,
    font=("Segoe UI", 15),
    bg="#1e293b",
    fg="white",
    insertbackground="white",
    relief="flat"
)
entry.pack(side="left", fill="x", expand=True, ipady=12)

# შეყვანილი მნიშვნელობის შესანახი ცვლადი
input_value = tk.StringVar()
closed = False

# ღილაკზე დაჭერისას შეყვანილი ტექსტის შენახვა
def submit(event=None):
    input_value.set(entry.get())


# პროგრამის გაგრძელების ღილაკი
submit_button = tk.Button(
    input_frame,
    text="CONTINUE  →",
    font=("Segoe UI", 11, "bold"),
    bg="#38bdf8",
    fg="#0b1120",
    activebackground="#7dd3fc",
    relief="flat",
    cursor="hand2",
    command=submit,
    padx=25,
    pady=12
)
submit_button.pack(side="right", padx=(12, 0))
entry.bind("<Return>", submit)

# ჩვეულებრივი print ფუნქციის ნაცვლად ტექსტის ფანჯარაში გამოტანა
def gui_print(*args, sep=" ", end="\n"):
    message = sep.join(str(arg) for arg in args) + end
    output.configure(state="normal")
    output.insert("end", message)
    output.see("end")
    output.configure(state="disabled")
    root.update_idletasks()


# მომხმარებლისგან ტექსტის მიღება
# პაროლის შეყვანისას სიმბოლოები დაიმალება
def gui_input(prompt=""):
    prompt_label.configure(text=prompt)
    entry.delete(0, "end")

    if "password" in prompt.lower():
        entry.configure(show="*")
    else:
        entry.configure(show="")

    entry.focus_set()
    root.wait_variable(input_value)

    if closed:
        root.destroy()
        raise SystemExit

    value = input_value.get()
    entry.delete(0, "end")
    return value


# ფანჯრის დახურვისას პროგრამის შეჩერება
def close_window():
    global closed
    closed = True
    input_value.set("")


root.protocol("WM_DELETE_WINDOW", close_window)

# input და print ფუნქციების გრაფიკულ ვერსიებთან დაკავშირება
print = gui_print
input = gui_input


# JSON ფაილიდან მონაცემების წაკითხვა
# თუ ფაილი არ არსებობს პროგრამა ცარიელ სიას შექმნის
def load_data(filename):
    if not os.path.exists(filename):
        with open(filename, "w", encoding="utf-8") as file:
            json.dump([], file)

    with open(filename, "r", encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, list):
        raise ValueError(filename + " must contain a list")

    return data


# მონაცემების JSON ფაილში შენახვა
def save_data(filename, data):
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)


# მომხმარებლების და ანგარიშების ძველი მონაცემების ჩატვირთვა
users = load_data("users.json")
secrets_data = load_data("secrets.json")
transactions = load_data("transactions.json")
current = None


# ახალი ანგარიშის ნომრის შექმნა
# ნომერი უკვე არსებულ ანგარიშებს არ უნდა ემთხვეოდეს
def generate_account_number():
    existing_numbers = set()

    for user in users:
        if user.get("account_number"):
            existing_numbers.add(str(user["account_number"]))

    for account in secrets_data:
        if account.get("account_number"):
            existing_numbers.add(str(account["account_number"]))

    while True:
        number = "".join(
            str(secure_random.randbelow(10))
            for _ in range(36)
        )

        if number not in existing_numbers:
            return number


# ძველი მომხმარებლებისთვის დაკარგული მონაცემების დამატება
for user in users:
    user.setdefault("balance", 0)

    if not user.get("account_number"):
        old_account = None

        for account in secrets_data:
            if account.get("user_id") == user.get("id"):
                old_account = account.get("account_number")
                break

        if old_account:
            user["account_number"] = old_account
        else:
            user["account_number"] = generate_account_number()
            secrets_data.append({
                "user_id": user.get("id"),
                "account_number": user["account_number"]
            })

# განახლებული მონაცემების შენახვა
save_data("users.json", users)
save_data("secrets.json", secrets_data)


# მომხმარებლის ID-ის მიხედვით ტრანზაქციების დამატება
def add_transaction(user_id, transaction_type, amount, details):
    transaction = {
        "user_id": user_id,
        "type": transaction_type,
        "amount": round(amount, 2),
        "details": details,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    transactions.append(transaction)
    save_data("transactions.json", transactions)


# რეგისტრაციის ფუნქცია
# ამოწმებს სახელს და პაროლს და ქმნის ახალ ანგარიშს
def registration():
    global current

    user_login = input("Enter your name: ").strip()
    user_password = input("Enter your password: ").strip()

    if not user_login or not user_password:
        print("Name and password cannot be empty!")
        return False

    # ერთი და იგივე სახელი მეორედ ვერ დარეგისტრირდება
    for user in users:
        if user.get("name", "").lower() == user_login.lower():
            print("This name is already used!")
            return False

    # ახალი მომხმარებლისთვის უნიკალური ID-ის შექმნა
    user_id = max(
        (user.get("id", 0) for user in users),
        default=0
    ) + 1

    # ახალი ანგარიშის ნომრის შექმნა
    account_number = generate_account_number()

    # ახალი მომხმარებლის სიაში დამატება
    new_user = {
        "id": user_id,
        "name": user_login,
        "password": user_password,
        "account_number": account_number,
        "balance": 0
    }

    users.append(new_user)
    current = new_user

    # ანგარიშის ნომრის ძველ დამხმარე ფაილშიც შენახვა
    secrets_data.append({
        "user_id": user_id,
        "account_number": account_number
    })

    save_data("users.json", users)
    save_data("secrets.json", secrets_data)

    print("Registration Successful!")
    print("Your Account Number:", account_number)
    return True


# მომხმარებლის ავტორიზაცია
# არასწორი მონაცემების შემთხვევაში სამი ცდა აქვს
def login():
    global current

    for attempt in range(3):
        user_login = input("Enter your name: ").strip()
        user_password_login = input("Enter your password: ").strip()

        for user in users:
            if (
                user.get("name", "").lower() == user_login.lower()
                and user.get("password") == user_password_login
            ):
                current = user
                print("Login Successful!")
                print("Your Account Number:", current["account_number"])
                return True

        print("Incorrect name or password!")
        print("Attempts left:", 2 - attempt)

    current = None
    return False


# ადმინისტრატორის ავტორიზაცია
# არასწორი მონაცემების შემთხვევაში სამი ცდა აქვს
def admin_login():
    admin_name = "Saba"
    admin_password = "Gvasalia"

    for attempt in range(3):
        user_login = input("Enter admin name: ").strip()
        user_password_login = input("Enter admin password: ").strip()

        if user_login == admin_name and user_password_login == admin_password:
            print("You Joined As Administrator!")
            return True

        print("Wrong login details!")
        print("Attempts left:", 2 - attempt)

    return False


# თანხის სწორად შეყვანის შემოწმება
def get_amount(prompt):
    try:
        amount = float(input(prompt))
    except ValueError:
        print("Please enter a number!")
        return None

    # თანხა უნდა იყოს დადებითი და სასრული
    if not math.isfinite(amount) or amount <= 0:
        print("Amount must be greater than zero!")
        return None

    return round(amount, 2)


# ანგარიშზე თანხის შეტანა
def deposit_money():
    amount = get_amount("How much money do you want to deposit: ")

    if amount is None:
        return

    new_balance = current["balance"] + amount

    # ძალიან დიდი ან არასწორი რიცხვი არ მიიღება
    if not math.isfinite(new_balance):
        print("Invalid amount!")
        return

    current["balance"] = round(new_balance, 2)
    save_data("users.json", users)
    add_transaction(current["id"], "Deposit", amount, "Money added to account")

    print("Deposit Successful!")
    print(f"Your balance is ${current['balance']:.2f}")


# ანგარიშიდან თანხის გამოტანა
def withdraw_money():
    amount = get_amount("How much money do you want to withdraw: ")

    if amount is None:
        return

    # მომხმარებელი საკუთარ ბალანსზე მეტს ვერ გამოიტანს
    if amount > current["balance"]:
        print("Insufficient balance!")
        return

    current["balance"] = round(current["balance"] - amount, 2)
    save_data("users.json", users)
    add_transaction(current["id"], "Withdraw", amount, "Money withdrawn from account")

    print("Withdraw Successful!")
    print(f"Your balance is ${current['balance']:.2f}")


# თანხის სხვა მომხმარებელთან გადარიცხვა
# მიმღები ანგარიშის ნომრით მოიძებნება
def transfer_money():
    receiver_number = input("Enter receiver account number: ").strip()

    receiver = None
    for user in users:
        if user.get("account_number") == receiver_number:
            receiver = user
            break

    if receiver is None:
        print("Account was not found!")
        return

    # საკუთარ ანგარიშზე გადარიცხვა საჭირო არ არის
    if receiver["id"] == current["id"]:
        print("You cannot transfer money to yourself!")
        return

    amount = get_amount("How much money do you want to transfer: ")

    if amount is None:
        return

    # გადარიცხვისთვის საკმარისი თანხა უნდა არსებობდეს
    if amount > current["balance"]:
        print("Insufficient balance!")
        return

    current["balance"] = round(current["balance"] - amount, 2)
    receiver["balance"] = round(receiver["balance"] + amount, 2)

    save_data("users.json", users)

    # ორივე მომხმარებლის ისტორიაში ინახება გადარიცხვა
    add_transaction(
        current["id"],
        "Transfer sent",
        amount,
        "Sent to " + receiver["name"]
    )

    add_transaction(
        receiver["id"],
        "Transfer received",
        amount,
        "Received from " + current["name"]
    )

    print("Transfer Successful!")
    print("Sent to:", receiver["name"])
    print(f"Your balance is ${current['balance']:.2f}")


# მომხმარებლის ბოლო ათი ოპერაციის ჩვენება
def show_history():
    user_transactions = []

    for transaction in transactions:
        if transaction.get("user_id") == current["id"]:
            user_transactions.append(transaction)

    if not user_transactions:
        print("You do not have any transactions yet!")
        return

    print("----- TRANSACTION HISTORY -----")

    for transaction in user_transactions[-10:][::-1]:
        print("Date:", transaction.get("date", "Unknown"))
        print(f"Amount: ${transaction.get('amount', 0):.2f}")
        print("Details:", transaction.get("details", ""))
        print("-------------------------------")


# მომხმარებლის ანგარიშის ინფორმაციის ჩვენება
def show_account():
    print("----- MY ACCOUNT -----")
    print("Name:", current["name"])
    print("Account number:", current["account_number"])
    print(f"Balance: ${current['balance']:.2f}")


# მომხმარებლის საბანკო მენიუ
# ყველა მომხმარებელი ერთსა და იმავე ფუნქციას იყენებს
def bank_menu():
    global current

    while True:
        print("📱 BANK MENU")
        print("1. Deposit Money")
        print("2. Withdraw Money")
        print("3. Check Balance")
        print("4. Transfer Money")
        print("5. Transaction History")
        print("6. My Account")
        print("7. Log Out")
        print("8. Close The App")

        choice = input("Enter number: ").strip()

        if choice == "1":
            deposit_money()

        elif choice == "2":
            withdraw_money()

        elif choice == "3":
            print(f"Your balance is ${current['balance']:.2f}")

        elif choice == "4":
            transfer_money()

        elif choice == "5":
            show_history()

        elif choice == "6":
            show_account()

        elif choice == "7":
            print("You have been logged out!")
            current = None
            return "logout"

        elif choice == "8":
            print("Thanks for using our bank!")
            current = None
            return "exit"

        else:
            print("Wrong number! Try Again!")


# ადმინისტრატორის მენიუ
# აჩვენებს მომხმარებლების რაოდენობას და ანგარიშების ჯამურ ბალანსს
def admin_menu():
    while True:
        print("----- ADMIN MENU -----")
        print("1. Check User Count")
        print("2. Check Total Balance")
        print("3. Show All Users")
        print("4. Back To Main Menu")
        print("5. Close The App")

        choice = input("Enter number: ").strip()

        if choice == "1":
            print("Total users:", len(users))

        elif choice == "2":
            total_balance = sum(user.get("balance", 0) for user in users)
            print(f"Total balance: ${total_balance:.2f}")

        elif choice == "3":
            if not users:
                print("There are no users yet!")
            else:
                for user in users:
                    print("Name:", user.get("name", "Unknown"))
                    print("Account:", user.get("account_number", "Unknown"))
                    print(f"Balance: ${user.get('balance', 0):.2f}")
                    print("-----------------------")

        elif choice == "4":
            return "back"

        elif choice == "5":
            print("Goodbye Admin!")
            return "exit"

        else:
            print("Wrong number! Try Again!")


# მთავარი მენიუ
# მომხმარებელს შეუძლია შესვლა ან ახალი ანგარიშის შექმნა
running = True

while running:
    print("📱 BANK SYSTEM")
    print("1. Admin Login")
    print("2. Registration")
    print("3. Login")
    print("4. Close The App")

    choice = input("Enter number: ").strip()

    if choice == "1":
        if admin_login():
            result = admin_menu()
            if result == "exit":
                running = False

    elif choice == "2":
        if registration():
            result = bank_menu()
            if result == "exit":
                running = False

    elif choice == "3":
        # საბანკო მენიუ მხოლოდ წარმატებული ავტორიზაციის შემდეგ გაიხსნება
        if login():
            result = bank_menu()
            if result == "exit":
                running = False

    elif choice == "4":
        print("Thank you for using our bank!")
        running = False

    else:
        print("Invalid choice!")

# პროგრამის დასრულებისას ფანჯრის დახურვა
root.destroy()
