# The two oldest ages function/method needs to be completed. It should take an array of numbers as its argument and return the two highest numbers within the array. The returned value should be an array in the format [second oldest age,  oldest age].

# The order of the numbers passed in could be any order. The array will always include at least 2 items. If there are two or more oldest age, then return both of them in array format.
def two_oldest_ages(ages):
    return sorted(ages) [-2:]

# The first input array is the key to the correct answers to an exam, like ["a", "a", "b", "d"]. The second one contains a student's submitted answers.

# The two arrays are not empty and are the same length. Return the score for this array of answers, giving +4 for each correct answer, -1 for each incorrect answer, and +0 for each blank answer, represented as an empty string (in C the space character is used).

# If the score < 0, return 0.
def check_exam(arr1,arr2):
    score=0
    for correct, student in zip(arr1, arr2):
        if student == "":
            continue
        elif student == correct:
            score += 4
        else:
            score -= 1
            
    return max(0, score)
