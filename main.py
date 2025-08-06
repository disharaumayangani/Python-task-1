
# main.py

from inputs import get_numbers
from calculator import add

def main():
    while True:
        num1, num2 = get_numbers()
        add(num1, num2)

        again = input("Do you want to add more numbers? (yes/no): ").strip().lower()
        if again != 'yes':
            print("Exiting the program. Goodbye!")
            break

if __name__ == "__main__":
    main()

