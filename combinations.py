def fact(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

def combinations(n, k):
    if k < 0 or k > n:
        return 0
    return fact(n) // (fact(k) * fact(n - k))

n, k = 5, 2
print(f"Number of ways to choose {k} from {n} is: {combinations(n, k)}")