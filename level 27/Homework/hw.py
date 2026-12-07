numbers = [1,2,3,4,5,6,7,8,9,10]

new_number = list(map(lambda x: x ** 2, numbers))

print(numbers, new_number)
#შევქმენით რიცხების და შემდეგ map,lambda ფუნქციების გამოყენებით  რიცხვები ავიყვანეთ კვადრატში და დავეჭდეთ საწყისი ციფრები და ასევე ახალი სიაც 

numbers = [3,4,5,8,9,10,15]

new_number = list(map(lambda x: x * 2, numbers))

print(new_number)
#მოცემულია რიცხვები და filter() , lambda ფუნქციებით მეშვეობით  გავფილტრეთ და ახალ სიაში დარჩა მხოლოდ ლუწი რიცხვები 
def calculate_sum(*args):
    total = 0
    for sum in args: 
        total += sum
    return(total)

calculate_sum (14,30)
#მოცემულია ფუნქცია რომელიც ითვლის ჯამს რიცხვებისას +used(*args)დახმარებით 

def student_info(name,surname,**kwargs):
    print(name)
    print(surname)
    print(kwargs)

student_info(name="Saba",surname="Gvasalia",age=16,point=87,)
#ეს ფუნქცია გვეხმარება დავბეჭდოთ სწორი ინფორმაცია + used(**kwargs)