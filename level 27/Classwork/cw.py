numbers = [1,19,13,4,17,6,18,8,9,10]

multiplied = list(map(lambda x: x * 2, numbers))


odd_numbers = list(filter(lambda x: x % 2 != 0, multiplied))

print("გამრავლებული რიცხვები:", multiplied)
print("კენტი რიცხვები:", odd_numbers)
# ეს პროგრამა ქმნის 10 რიცხვისგან შემდგარ სიას map-ის გამოყენებით თითოეულ რიცხვს ამრავლებს ორზე ხოლო filter-ის გამოყენებით ცდილობს დატოვოს მხოლოდ კენტი რიცხვები
def numbers(*args):
    for number in args:
        print(number)

numbers(10, 20, 30, 40, 50)
# ბეჭდავს ციფრებს რომელიც მოცემულია numbers -ში + used(*args)
def information(name,age,**kwargs):
    print(name)
    print(age)
    print(kwargs)
    
information(name="Saba", age=16, city="Tbilisi")
#ეს ფუნქცია ბეჭდავს სწორ ინფრომაციას + used(**kwargs)