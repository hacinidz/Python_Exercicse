def fact(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * fact(n - 1)

def combinations(n, k):
    if k < 0 or k > n:
        return 0
    return fact(n) // (fact(k) * fact(n - k))

n, k = 5, 2
print(f"Number of ways to choose {k} from {n} is: {combinations(n, k)}")