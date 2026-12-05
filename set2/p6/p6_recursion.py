# Name: GALLANONGO, GILBERT B.
# Section: IV-BSIT B
# Activity: P6 - Recursion Toolkit
# Date: December 4, 2026
 
 
# Base case: n == 0.
# Recursive call: factorial(n - 1).
def factorial(n):
    if n == 0:
        return 1
 
    return n * factorial(n - 1)
 
 
# Base cases: n == 0 and n == 1.
# Recursive calls: fibonacci(n - 1) and fibonacci(n - 2).
def fibonacci(n):
    if n <= 1:
        return n
 
    return fibonacci(n - 1) + fibonacci(n - 2)
 
 
# Base case: n == 0.
# Recursive call: sum_numbers(n - 1).
def sum_numbers(n):
    if n == 0:
        return 0
 
    return n + sum_numbers(n - 1)
 
 
# Base cases: empty list returns False; matching first item returns True.
# Recursive call: search(items[1:], target).
def search(items, target):
    if not items:
        return False
 
    if items[0] == target:
        return True
 
    return search(items[1:], target)
 
 
def read_number(maximum):
    while True:
        try:
            number = int(input(f"Enter n (0-{maximum}): "))
 
            if not 0 <= number <= maximum:
                raise ValueError
 
            return number
        except ValueError:
            print(f"Enter a whole number from 0 to {maximum}.")
 
 
def main():
    print("GALLANONGO, GILBERT B. | IV-BSIT B")
 
    while True:
        print("\n1. Factorial")
        print("2. Fibonacci")
        print("3. Sum from 1 to n")
        print("4. Recursive search")
        print("0. Exit")
 
        choice = input("Choose: ").strip()
 
        if choice == "1":
            n = read_number(100)
            print(f"{n}! = {factorial(n)}")
 
        elif choice == "2":
            # Limit input to keep the recursive calculation responsive.
            n = read_number(25)
            print(f"F({n}) = {fibonacci(n)}")
 
            # The loop is outside the recursive function.
            terms = [fibonacci(index) for index in range(n)]
            print(f"First {n} terms starting at F(0): {terms}")
 
        elif choice == "3":
            n = read_number(100)
            print(f"Sum from 1 to {n} = {sum_numbers(n)}")
 
        elif choice == "4":
            text = input("Enter items separated by commas: ").strip()
            items = [
                item.strip()
                for item in text.split(",")
                if item.strip()
            ]
 
            if len(items) > 100:
                print("Enter at most 100 items.")
                continue
 
            target = input("Target: ").strip()
            print(f"Found: {search(items, target)}")
 
        elif choice == "0":
            print("Goodbye!")
            break
 
        else:
            print("Invalid choice.")
 
 
if __name__ == "__main__":
    main()
