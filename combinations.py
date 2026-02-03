import math

def combinations(n, k):
    if k < 0 or k > n:
        return 0
    return math.comb(n, k)

n = 5
k = 2
print(f"Number of ways to choose {k} from {n} is: {combinations(n, k)}")