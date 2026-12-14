def is_prime(n):

    # 0, 1 and negative numbers are not prime
    if n <= 1:
        return False

    # Check divisibility from 2 to n-1
    for i in range(2, n):
        if n % i == 0:
            return False

    return True


# Take input from user
num = int(input("Enter a number: "))

# Check and display result
if is_prime(num):
    print("Prime Number")
else:
    print("Not a Prime Number")