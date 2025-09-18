min_number = None
max_number = None
while True:
    user_input = input("Enter a number (leave blank to stop): ")
    if user_input == "":
        break
    number = float(user_input)
    if min_number is None or number < min_number:
        min_number = number
    if max_number is None or number > max_number:
        max_number = number
if "min_number is not None and max_number is not None":
    print("Smallest number entered:", min_number)
    print("Largest number entered:", max_number)
else:
    print("No numbers were entered.")


