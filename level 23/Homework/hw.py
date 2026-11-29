numbers = []

for i in range(10):
    num = int(input("Enter a number: "))
    numbers.append(num)

even_numbers = [num for num in numbers if num % 2 == 0]

print(even_numbers)
# ეს პროგრამა მომხმარებელს შეაყვანინებს 10 რიცხვს და List Comprehension-ის გამოყენებით შექმნის ახალ სიას, რომელშიც მხოლოდ ლუწი რიცხვები იქნება.

words = ["apple", "banana", "orange", "grape", "melon"]

uppercase_words = [word.upper() for word in words]

print(uppercase_words)
# ეს პროგრამა შეიცავს სიტყვების სიას და List Comprehension-ის გამოყენებით ყველა სიტყვას გადაიყვანს დიდ ასოებში (Uppercase).

try:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    result = num1 / num2
    print(result)

except ValueError:
    print("Please enter numbers only!")

except ZeroDivisionError:
    print("Cannot divide by zero!")
 # ეს პროგრამა მომხმარებელს შეაყვანინებს ორ რიცხვს და შეასრულებს გაყოფას. Try Except-ის გამოყენებით თავიდან აიცილებს შეცდომას, თუ მომხმარებელი ტექსტს შეიყვანს ან მეორე რიცხვი იქნება 0.   

try:
    age = int(input("Enter your age: "))

    future_age = age + 5

    print("Your age after 5 years:", future_age)

except ValueError:
    print("Please enter a valid age!")
    # ეს პროგრამა მომხმარებელს შეაყვანინებს ასაკს და გამოთვლის, რამდენი წლის იქნება 5 წლის შემდეგ. Try Except-ის გამოყენებით გაუმკლავდება შემთხვევას, როდესაც მომხმარებელი რიცხვის ნაცვლად ტექსტს შეიყვანს.