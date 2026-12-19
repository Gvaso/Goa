# Task
# Write a function that checks if two non-negative integers make an "interlocking binary pair".

# Interlock ?
# numbers can be interlocked if their binary representations have no 1's in the same place
# comparisons are made by bit position, starting from right to left (see the examples below)
# when representations are of different lengths, the unmatched left-most bits are ignored
def interlockable(a, b):
    return (a & b) == 0

# Input:

# a string strng
# an array of strings arr
# Output of function contain_all_rots(strng, arr) (or containAllRots or contain-all-rots):

# a boolean true if all rotations of strng are included in arr
# false otherwise
def contain_all_rots(strng, arr):
    for i in range(len(strng)):
        rotation = strng[i:] + strng[:i]

        if rotation not in arr:
            return False

    return True
