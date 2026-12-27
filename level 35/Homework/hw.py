# In John's car the GPS records every s seconds the distance travelled from an origin (distances are measured in an arbitrary but consistent unit). For example, below is part of a record with s = 15:

def gps(s, x):
    import math

import math

def gps(s, x):
    if len(x) <= 1:
        return 0
    
    max_speed = max(
        (3600 * (x[i + 1] - x[i])) / s
        for i in range(len(x) - 1)
    )
    return math.floor(max_speed)

 # An ordered sequence of numbers from 1 to N is given. One number might have been deleted from it, then the remaining numbers were mixed. Find the number that was deleted.
def find_deleted_number(arr, mixed_arr):
    return sum(arr) - sum(mixed_arr)