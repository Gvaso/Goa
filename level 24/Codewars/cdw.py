# Consider an array/list of sheep where some sheep may be missing from their place. We need a function that counts the number of sheep present in the array (true means present).
def count_sheeps(sheep):
    total = 0 

    for i in sheep: 
        if i == True:
                total += 1 
    return total 

# There is a bus moving in the city which takes and drops some people at each bus stop.

# You are provided with a list (or array) of integer pairs. Elements of each pair represent the number of people that get on the bus (the first item) and the number of people that get off the bus (the second item) at a bus stop.

# Your task is to return the number of people who are still on the bus after the last bus stop (after the last array). Even though it is the last bus stop, the bus might not be empty and some people might still be inside the bus, they are probably sleeping there :D
def number(bus_stops):
    people = 0

    for stop in bus_stops:
            people += stop[0]
            people -= stop[1]

    return people

# In this kata you get the start number and the end number of a region and should return the count of all numbers except numbers with a 5 in it. The start and the end number are both inclusive!

def dont_give_me_five(start,end):
    total = 0 

    for i in range(start, end + 1 ):
        if "5" not in str(i):
                total += 1 

    return total

# As a part of this Kata, you need to create a function that when provided with a triplet, returns the index of the numerical element that lies between the other two elements.

# The input to the function will be an array of three distinct numbers (Haskell: a tuple).
def gimme(input_array):
    sorted_array = sorted(input_array)
    middle = sorted_array[1]

    return input_array.index(middle)