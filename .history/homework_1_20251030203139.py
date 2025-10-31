# --- Personal information section ---
name = "Nikoloz"        # ჩაწერე შენი სახელი
age = 20                # ჩაწერე შენი ასაკი
has_coded_before = True # ჩაწერე True ან False, კოდირებული გაქვს თუ არა ოდესმე

print("Name:", name)
print("Age:", age)
print("Have you coded before?:", has_coded_before)

# --- Math operations section ---
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

print("\n--- Results ---")
print("Sum:", num1 + num2)
print("Difference:", num1 - num2)
print("Product:", num1 * num2)

# გავუყოთ ისე, რომ არ გამოიტანოს შეცდომა ნულზე გაყოფისას
if num2 != 0:
    print("Quotient:", num1 / num2)
else:
    print("Quotient: cannot divide by zero")

print("Is first > second?", num1 > num2)
print("Is first < second?", num1 < num2)
print("Are they equal?", num1 == num2)

# --- Minutes to hours conversion ---
minutes = int(input("\nEnter number of minutes: "))
hours = minutes / 60  # ტიპების გარდაქმნა (type casting)
print(f"{minutes} minutes equals {hours} hours")
