# Tip to the waiter
def total_calc(bill_amount, tip_perc):
    total = bill_amount * (1 + 0.01 * tip_perc)
    total = round(total, 2)
    print(f"Please pay ${total}")


total_calc(20, 10)

# Cube of the cube


def cube(n):
    return n ** 3


def check_and_cube(n):
    if n % 3 == 0:
        print(f"{n} is divisible by 3. Cube = {cube(n)}")
    else:
        print(f"{n} is not divisible by 3. Cube = {cube(n)}")

check_and_cube(int(input("Enter a no.: ")))
check_and_cube(int(input("Enter a no.: ")))

#Factorial
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)
    

num = int(input("Enter a number: "))
if num < 0:
    print("Negative no not allowed")
    
else:

    print(f"Factorial of {num} = {factorial(num)}")


    
