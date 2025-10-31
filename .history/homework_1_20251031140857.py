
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

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

print(num1 + num2) #15
print(num2 - num1) #5   
print(num1 * num2) #50
print(num2 / num1) #2.0
print(num2 // num1) #2
print(num2 % num1) #0
print(num1 ** 2) #25


minutes = input("Enter number of minutes: ")
minutes = float(minutes)
hours = minutes / 60
print(f"{minutes} minutes equals {hours:.2f} hours")
