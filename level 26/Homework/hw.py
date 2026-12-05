# Take an integer n (n >= 0) and a digit d (0 <= d <= 9) as an integer.

# Square all numbers k (0 <= k <= n) between 0 and n.

# Count the numbers of digits d used in the writing of all the k**2.

# Implement the function taking n and d as parameters and returning this count.
def nb_dig(n, d):
    total = 0

    for k in range(n + 1):
        square = k ** 2
        total += str(square).count(str(d))

    return total
#     If we list all the natural numbers below 10 that are multiples of 3 or 5, we get 3, 5, 6 and 9. The sum of these multiples is 23.

# Finish the solution so that it returns the sum of all the multiples of 3 or 5 below the number passed in.

# Additionally, if the number is negative, return 0.

# Note: If a number is a multiple of both 3 and 5, only count it once.
def solution(number):
    total=0 
    for i  in range(0,number):
        if i%3==0 or i%5==0 :
            total+=i
    return total
#   Write a function that takes in a string of one or more words, and returns the same string, but with all words that have five or more letters reversed (just like the name of this kata). Strings passed in will consist of only letters and spaces. Words will be separated by exactly one space. There will be no leading or trailing spaces.
def spin_words(s):
    w=s.split()
    list=[]
    for i in w:
        if len(i)>=5:
            list.append(i[::-1])
        else: list.append(i)
    return " ".join(list)

#In mathematics, the factorial of a non-negative integer n, denoted by n!, is the product of all positive integers less than or equal to n. For example: 5! = 5 * 4 * 3 * 2 * 1 = 120. By convention the value of 0! is 1.

# Write a function to calculate factorial for a given input. If input is below 0 or above 12 throw an exception of type ArgumentOutOfRangeException (C#) or IllegalArgumentException (Java) or RangeException (PHP) or throw a RangeError (JavaScript) or ValueError (Python) or return -1 (C)
def factorial(n):
    if n<0 or n>12:
        raise ValueError("It's Too Big!")
    if n==0:
        return 1
    sh=1
    for i in range(1,n+1):
        sh*=i
    return sh

# In this Kata, you will be given a string that may have mixed uppercase and lowercase letters and your task is to convert that string to either lowercase only or uppercase only based on:

# make as few changes as possible.
# if the string contains equal number of uppercase and lowercase letters, convert the string to lowercase.
def solve(s):
    lower=0
    upper=0
    for i in s: 
        if i.isupper():
            upper+=1
        else:lower+=1
    if upper>lower:
        return s.upper()
    else:return s.lower()

#The two oldest ages function/method needs to be completed. It should take an array of numbers as its argument and return the two highest numbers within the array. The returned value should be an array in the format [second oldest age,  oldest age].

# The order of the numbers passed in could be any order. The array will always include at least 2 items. If there are two or more oldest age, then return both of them in array format.
def two_oldest_ages(ages):
    return sorted(ages)[-2:]
#     As a part of this Kata, you need to create a function that when provided with a triplet, returns the index of the numerical element that lies between the other two elements.

# The input to the function will be an array of three distinct numbers (Haskell: a tuple).
def gimme(input_array):
    s = sorted(input_array)
    return input_array.index(s[1])