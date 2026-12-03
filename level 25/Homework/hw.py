
try:
    age = int(input("შეიყვანეთ თქვენი ასაკი: "))

    if age < 0 or age > 120:
        raise ValueError("ასაკი უნდა იყოს 0-დან 120-მდე!")

except ValueError as error:
    print("შეცდომა:", error)

else:
    print("ასაკი ვალიდურია!")

finally:
    print("პროგრამა დასრულდა!")
#ეს პროგრამა მომხმარებელს სთხოვს ასაკის შეყვანას, ამოწმებს არის თუ არა შეყვანილი მონაცემი სწორი და ასაკი 0-დან 120-მდე. შეცდომის შემთხვევაში გამოაქვს შესაბამისი შეტყობინება


numbers = []

try:
    for i in range(5):
        number = input("შეიყვანეთ რიცხვი: ")

        if not number.lstrip("-").isdigit():
            raise ValueError("გთხოვთ, შეიყვანოთ მხოლოდ რიცხვი!")

        numbers.append(int(number))

except ValueError as error:
    print("შეცდომა:", error)

else:
    average = sum(numbers) / len(numbers)
    print("საშუალო არითმეტიკული:", average)

finally:
    print("მონაცემების შემოწმება დასრულებულია!")
#ეს პროგრამა მომხმარებელს სთხოვს 5 რიცხვის შეყვანას, ინახავს მათ სიაში და თუ ყველა რიცხვი სწორად არის შეყვანილი, ითვლის მათ საშუალო არითმეტიკულს.


products = {
    "Laptop": 5,
    "Phone": 10,
    "Tablet": 3,
    "Headphones": 8
}

def sell_product(name, quantity):
    if name not in products:
        raise KeyError("ასეთი პროდუქტი არ არსებობს!")

    if quantity <= 0:
        raise ValueError("რაოდენობა უნდა იყოს დადებითი!")

    if quantity > products[name]:
        raise ValueError("საწყობში არ არის საკმარისი რაოდენობა!")

    products[name] -= quantity


while True:
    print()
    print("ხელმისაწვდომი პროდუქტები:", products)

    name = input("შეიყვანეთ პროდუქტის სახელი (ან exit დასრულებისთვის): ")

    if name.lower() == "exit":
        break

    try:
        quantity = int(input("შეიყვანეთ გასაყიდი რაოდენობა: "))
        sell_product(name, quantity)

    except KeyError as error:
        print("შეცდომა:", error)

    except ValueError as error:
        print("შეცდომა:", error)

    else:
        print("პროდუქტი წარმატებით გაიყიდა!")

    finally:
        print("გაყიდვის ოპერაცია დასრულებულია!")

print()
print("საწყობში დარჩენილი პროდუქტები:")

for name, quantity in products.items():
    print(name, "-", quantity)
#ეს პროგრამა წარმოადგენს მაღაზიის ინვენტარის მართვის სისტემას, რომლის საშუალებითაც მომხმარებელს შეუძლია პროდუქტების გაყიდვა, საწყობში რაოდენობის კონტროლი და დარჩენილი პროდუქტების ნახვა. შეცდომის შემთხვევაში პროგრამა გამოიტანს შესაბამის შეტყობინებას.