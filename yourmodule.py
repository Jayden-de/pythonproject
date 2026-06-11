def square(n):
    return n*n

def add_one(n):
    return n+1

#소수판별함수  
def is_prime(x):
    for i in range(2, x):
        if x % i == 0:
            return False
    return True