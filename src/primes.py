from typing import List

list = []

def is_prime(number: int) -> bool:
    """
    Check if a given number is prime
    """
    if number is 1:
        return False

    for i in range(2, number):
        if number % i == 0:
            return False
        return True

def calc_prime_numbers(n: int) -> List[int]:
    """
    Collect primes from 2 up to and including n
    """
    for i in range(2, n):
        if is_prime(i):
            list.append(i)
    return list

if __name__ == "__main__":
    n = 50
    primes_up_to_n = calc_prime_numbers(n)
    print(f"Primes up to {n}: {primes_up_to_n}")
