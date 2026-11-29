# Name: GALLANONGO, GILBERT B.
# Section: IV-BSIT B
# ELEC 4 - P4 Safe Menu Program
# Date: November 21, 2026

def divide_numbers():
    print("\n========== DIVISION ==========")

    try:
        # Kumuha ng dalawang numbers.
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        result = num1 / num2

    except ValueError:
        print("Error: Please enter valid numbers.")

    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")

    else:
        print(f"Result: {result}")

    finally:
        print("Division process finished.")

def open_text_file():
    print("\n========== OPEN TEXT FILE ==========")

    filename = input("Enter file name: ").strip()

    try:
        # Subukan buksan yung file.
        with open(filename, "r", encoding="utf-8") as file:
            content = file.read()

    except FileNotFoundError:
        print("Error: File not found.")

    except PermissionError:
        print("Error: You don't have permission to open this file.")

    except UnicodeError:
        print("Error: Please choose a UTF-8 text file.")

    except (OSError, ValueError):
        print("Error: Cannot open this path as a text file.")

    else:
        print("\nFile content:")
        print(content)

    finally:
        print("File reading process finished.")

def main():
    while True:
        print("\n========== SAFE MENU PROGRAM ==========")
        print("1. Divide Two Numbers")
        print("2. Open a Text File")
        print("3. Exit")
        print("=======================================")

        choice = input("Enter your choice: ")

        if choice == "1":
            divide_numbers()

        elif choice == "2":
            open_text_file()

        elif choice == "3":
            print("Exiting program...")
            break

        else:
            print("Invalid menu choice. Please try again.")

if __name__ == "__main__":
    main()