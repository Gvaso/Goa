import tkinter as tk
import json
import secrets as secure_random
import os
import math

# Tkinter-ის მთავარი ფანჯარა და დიზაინი
root = tk.Tk()
root.title("BANK SYSTEM")
root.geometry("900x650")
root.configure(bg="#0b1120")
root.resizable(False, False)

title = tk.Label(root, text="BANK SYSTEM", font=("Segoe UI", 28, "bold"), bg="#0b1120", fg="#38bdf8")
title.pack(pady=(25, 5))
subtitle = tk.Label(root, text="DIGITAL BANKING", font=("Segoe UI", 11), bg="#0b1120", fg="#94a3b8")
subtitle.pack(pady=(0, 20))

# ტექსტური ველი პროგრამის შეტყობინებებისთვის
output = tk.Text(root, bg="#111c30", fg="#f1f5f9", font=("Consolas", 13), relief="flat", padx=20, pady=20, height=18, state="disabled")
output.pack(fill="both", expand=True, padx=35, pady=10)
prompt_label = tk.Label(root, text="", font=("Segoe UI", 12), bg="#0b1120", fg="#94a3b8")
prompt_label.pack(pady=5)
input_frame = tk.Frame(root, bg="#0b1120")
input_frame.pack(fill="x", padx=35, pady=(5, 25))
entry = tk.Entry(input_frame, font=("Segoe UI", 15), bg="#1e293b", fg="white", insertbackground="white", relief="flat")
entry.pack(side="left", fill="x", expand=True, ipady=12)
input_value = tk.StringVar()
closed = False

# ღილაკი შეყვანილ ტექსტს გადასცემს პროგრამას
def submit(event=None):
    input_value.set(entry.get())

submit_button = tk.Button(input_frame, text="CONTINUE  →", font=("Segoe UI", 11, "bold"), bg="#38bdf8", fg="#0b1120", activebackground="#7dd3fc", relief="flat", cursor="hand2", command=submit, padx=25, pady=12)
submit_button.pack(side="right", padx=(12, 0))
entry.bind("<Return>", submit)

# print-ის ნაცვლად ტექსტი Tkinter-ში გამოდის
def gui_print(*args, sep=" ", end="\n"):
    message = sep.join(str(arg) for arg in args) + end
    output.configure(state="normal")
    output.insert("end", message)
    output.see("end")
    output.configure(state="disabled")
    root.update_idletasks()

# input ელოდება ღილაკს ან Enter-ს; პაროლი დამალულია
def gui_input(prompt=""):
    prompt_label.configure(text=prompt)
    entry.delete(0, "end")
    entry.configure(show="*" if "password" in prompt.lower() else "")
    entry.focus_set()
    root.wait_variable(input_value)
    if closed:
        root.destroy()
        raise SystemExit
    value = input_value.get()
    entry.delete(0, "end")
    return value

# ფანჯრის დახურვა წყვეტს შეყვანის მოლოდინს
def close_window():
    global closed
    closed = True
    input_value.set("")

root.protocol("WM_DELETE_WINDOW", close_window)
print = gui_print
input = gui_input

# JSON ფაილის შექმნა და მონაცემების წაკითხვა
def load_data(filename):
    if not os.path.exists(filename):
        with open(filename, "w") as file:
            json.dump([], file)
    with open(filename, "r") as file:
        return json.load(file)

users = load_data("users.json")
secrets_data = load_data("secrets.json")
current = False

# ძველ მომხმარებლებს ბალანსი ემატებათ მხოლოდ თუ არ აქვთ
for i in users:
    i.setdefault("balance", 0)

# უნიკალური 36-ციფრიანი ანგარიშის ნომერი
def generate_account_number():
    while True:
        number = ''.join(str(secure_random.randbelow(10)) for i in range(36))
        exists = False
        for i in secrets_data:
            if i["account_number"] == number:
                exists = True
                break
        if not exists:
            return number

# რეგისტრაცია და ახალი მომხმარებლის მონაცემების შენახვა
def registration():
    global current
    user_login = input("Enter your name: ")
    user_password = input("Enter your password: ")
    user_exists = False
    for i in users:
        if i["name"] == user_login:
            user_exists = True
            break
    if user_exists:
        print("This name is already used! Try Again!")
        return False
    user_id = max((i["id"] for i in users), default=0) + 1
    account_number = generate_account_number()
    users.append({
        "id": user_id,
        "name": user_login,
        "password": user_password,
        "account_number": account_number,
        "balance": 0
    })
    # მიმდინარე მომხმარებელი არის ახლად დამატებული მომხმარებელი
    current = users[-1]
    secrets_data.append({"user_id": user_id, "account_number": account_number})
    with open("users.json", "w") as file:
        json.dump(users, file, indent=4)
    with open("secrets.json", "w") as file:
        json.dump(secrets_data, file, indent=4)
    print("Registration Successful!")
    print("Your Account Number:", account_number)
    return True

# ავტორიზაცია: სახელისა და პაროლის შედარება
def login():
    global current
    while True:
        user_login = input("Enter your name: ")
        user_password_login = input("Enter your password: ")
        matched = False
        for i in users:
            if i["name"] == user_login and i["password"] == user_password_login:
                matched = True
                current = i
                break
        if matched:
            print("Login Successful!")
            print("Your Account Number:", current["account_number"])
            return True
        else:
            print("Incorrect password!")

# ადმინისტრატორის ავტორიზაცია
def admin_login():
    admin_name = "Saba"
    admin_password = "Gvasalia"
    user_login = input("Enter your name: ")
    user_password_login = input("Enter your password: ")
    while admin_name != user_login or admin_password != user_password_login:
        print("Wrong! Try Again!")
        user_login = input("Enter your name: ")
        user_password_login = input("Enter your password:")
    print("You Joined As Administrator!")

# მთავარი მენიუს ციკლი
monacemi = True
while monacemi:
    print("📱 BANK MENU")
    print("----- BANK LOGIN/SIGNUP -----")
    print("1. Admin login")
    print("2. Registration")
    print("3. Login")
    print("4. Close The App")
    print("-----------------------------")
    choice = input("Enter number: ")
    if choice == "1":
        admin_login()
        while True:
            print("ADMIN MENU")
            print("----- HELLO ADMIN! -----")
            print("1. Check How Many User We Have!")
            print("2. Close The App")
            print("-----------------------------")
            choice = input("Enter number: ")
            if choice == "1":
                # len ითვლის სიაში მომხმარებლების რაოდენობას
                print(len(users))
            elif choice == "2":
                print("Bye Admin!")
                monacemi = False
                break
            else:
                print("Wrong Number! Try Again")
    elif choice == "2":
        # წარუმატებელი რეგისტრაციისას მენიუ არ იხსნება
        if not registration():
            continue
        # ციკლი ინარჩუნებს საბანკო მენიუს ყოველი მოქმედების შემდეგ
        while True:
            print("📱 BANK MENU")
            print("----- BANK -----")
            print("1. Deposite Money")
            print("2. Withdraw Money")
            print("3. Check Balance")
            print("4. Close The App")
            print("----------------")
            choice = input("Enter number: ")
            if choice == "1":
                # try/except იცავს პროგრამას არასწორი რიცხვისგან
                try:
                    deposite = float(input("Enter How Many $ You Want To Deposite: "))
                except ValueError:
                    print("Invalid amount!")
                    continue
                # დადებითი და სასრული თანხა ემატება ბალანსს
                if math.isfinite(deposite) and deposite > 0 and math.isfinite(current["balance"] + deposite):
                    current["balance"] += deposite
                    with open("users.json", "w") as file:
                        json.dump(users, file, indent=4)
                    print("Deposite Succsessful!")
                    print(f"Your Balance is {current['balance']}")
                else:
                    print("Invalid amount!")
            elif choice == "2":
                try:
                    withdraw = float(input("Enter How Many $ Your Want Withdraw: "))
                except ValueError:
                    print("Invalid amount!")
                    continue
                # თანხა არ უნდა აღემატებოდეს არსებულ ბალანსს
                if math.isfinite(withdraw) and 0 < withdraw <= current["balance"]:
                    current["balance"] -= withdraw
                    with open("users.json", "w") as file:
                        json.dump(users, file, indent=4)
                    print("Withdraw Succsessful!")
                    print(f"Your Balance is {current['balance']}")
                else:
                    print("Invalid amount or insufficient balance!")
            elif choice == "3":
                print(f"Your Balance is {current['balance']}")
            elif choice == "4":
                print("Thanks for using our bank!")
                monacemi = False
                break
            else:
                print("Wrong number! Try Again!")
    elif choice == "3":
        login()
        # ციკლი ინარჩუნებს საბანკო მენიუს ყოველი მოქმედების შემდეგ
        while True:
            print("📱 BANK MENU")
            print("----- BANK -----")
            print("1. Deposite Money")
            print("2. Withdraw Money")
            print("3. Check Balance")
            print("4. Close The App")
            print("----------------")
            choice = input("Enter number: ")
            if choice == "1":
                # try/except იცავს პროგრამას არასწორი რიცხვისგან
                try:
                    deposite = float(input("Enter How Many $ You Want To Deposite: "))
                except ValueError:
                    print("Invalid amount!")
                    continue
                # დადებითი და სასრული თანხა ემატება ბალანსს
                if math.isfinite(deposite) and deposite > 0 and math.isfinite(current["balance"] + deposite):
                    current["balance"] += deposite
                    with open("users.json", "w") as file:
                        json.dump(users, file, indent=4)
                    print("Deposite Succsessful!")
                    print(f"Your Balance is {current['balance']}")
                else:
                    print("Invalid amount!")
            elif choice == "2":
                try:
                    withdraw = float(input("Enter How Many $ Your Want Withdraw: "))
                except ValueError:
                    print("Invalid amount!")
                    continue
                # თანხა არ უნდა აღემატებოდეს არსებულ ბალანსს
                if math.isfinite(withdraw) and 0 < withdraw <= current["balance"]:
                    current["balance"] -= withdraw
                    with open("users.json", "w") as file:
                        json.dump(users, file, indent=4)
                    print("Withdraw Succsessful!")
                    print(f"Your Balance is {current['balance']}")
                else:
                    print("Invalid amount or insufficient balance!")
            elif choice == "3":
                print(f"Your Balance is {current['balance']}")
            elif choice == "4":
                print("Thanks for using our bank!")
                monacemi = False
                break
            else:
                print("Wrong number! Try Again!")
    elif choice == "4":
        print("Thank you for using our bank!")
        monacemi = False
        break
    else:
        print("Invalid choice!")

# მთავარი ციკლის დასრულებისას ფანჯარაც იხურება
root.destroy()