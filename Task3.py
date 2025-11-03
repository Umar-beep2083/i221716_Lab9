# divide.py
def main():
    a = float(input("Enter numerator: "))
    b = float(input("Enter denominator: "))

    if b == 0:
        print("Error: division by zero")
        return

    print("Quotient:", a / b)

if __name__ == "__main__":
    main()
