number = float(input("Please enter number in inches: "))
while True:
    if number < 0:
        print("Please stop converting.")
        break
    centimeter = 2.54 * number
    print(f"{number:.2f} inches = {centimeter:.2f} cm")
    number = float(input("Please enter number in inches: "))