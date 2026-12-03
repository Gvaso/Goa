# Write a function that takes a single non-empty string of only lowercase and uppercase ascii letters (word) as its argument, and returns an ordered list containing the indices of all capital (uppercase) letters in the string.
def capitals(word):
    return [i for i, c in enumerate(word) if c.isupper()]

# You will be given an array and a limit value. You must check that all values in the array are below or equal to the limit value. If they are, return true. Else, return false.

# You can assume all values in the array are numbers.
def small_enough(array, limit):
    for num in array:
        if num > limit:
            return False
    return True

# Write a function which takes a number as input and returns the sum of the absolute value of each of the number's decimal digits.
def sum_digits(n : int) -> int:
    n = abs(n)
    total = 0
    while n > 0:
        n, digit = divmod(n, 10)
        total += digit
    return total

# The two oldest ages function/method needs to be completed. It should take an array of numbers as its argument and return the two highest numbers within the array. The returned value should be an array in the format [second oldest age,  oldest age].

# The order of the numbers passed in could be any order. The array will always include at least 2 items. If there are two or more oldest age, then return both of them in array format.
def two_oldest_ages(ages):
    return sorted(ages)[-2:]

# The first input array is the key to the correct answers to an exam, like ["a", "a", "b", "d"]. The second one contains a student's submitted answers.

# The two arrays are not empty and are the same length. Return the score for this array of answers, giving +4 for each correct answer, -1 for each incorrect answer, and +0 for each blank answer, represented as an empty string (in C the space character is used).

# If the score < 0, return 0.
def check_exam(arr1,arr2):
    score = 0
    for correct, student in zip(arr1, arr2):
        if student == "":
            continue
        elif student == correct:
            score += 4
        else:
            score -= 1
    return max(0, score)
