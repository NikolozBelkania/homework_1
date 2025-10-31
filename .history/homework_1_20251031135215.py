
name = "Nikoloz"
age = 27                
has_coded_before = True 



print("Name:", name)
print("Age:", age)
print("Have you coded before?:", has_coded_before)
print("my name is  " + name + ", I am " + str(age) + " years old.")

print(5 == 5) #True
print(10 > 3) #True
print(4 < 1) #False
print(7 != 2) #True
print(3 >= 3) #True

nam1 = 5
nam2 = 10

print(nam1 + nam2) #15
print(nam2 - nam1) #5   
print(nam1 * nam2) #50
print(nam2 / nam1) #2.0
print(nam2 // nam1) #2
print(nam2 % nam1) #0
print(nam1 ** 2) #25



2️⃣ მომხმარებლისგან ორი რიცხვის მიღება
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

# მათემატიკური ოპერაციები და შედარებები
print("Sum:", num1 + num2)
print("Difference:", num1 - num2)
print("Product:", num1 * num2)
print("Quotient:", num1 / num2)
print("Is num1 > num2?", num1 > num2)
print("Is num1 < num2?", num1 < num2)
print("Are they equal?", num1 == num2)

# -----------------------------
# 3️⃣ ბოლო სექცია – წუთების საათებად გადაყვანა
# მომხმარებლისგან კითხულობს წუთების რაოდენობას
minutes = input("Enter number of minutes: ")

# ტიპის ჩამოსხმა (string → float)
minutes = float(minutes)

# გამოთვლა: 1 საათი = 60 წუთი
hours = minutes / 60

# შედეგის დაბეჭდვა ფორმატირებული წინადადების სახით
print(f"{minutes} minutes equals {hours:.2f} hours")
