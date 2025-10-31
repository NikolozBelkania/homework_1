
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


# Minutes to hours converter

# Step 1: Ask for minutes
minutes = input("Enter number of minutes: ")

# Step 2: Convert to float
minutes = float(minutes)

# Step 3: Calculate hours
hours = minutes / 60

# Step 4: Print formatted result
print(f"{minutes} minutes equals {hours:.2f} hours")
