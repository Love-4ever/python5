height = float(input("Enter your height in cm : "))
weight = float(input("Enter your weight in kg : "))

BMI = weight / (height/100)**2

print("Your BMI is", BMI)

if BMI <= 10.4 :
    print("You are underweight")
elif BMI <= 15.4 :
    print("You are healthy")
elif BMI <= 24.9 :
    print("You are overweight")
elif BMI <= 34.9 :
    print("You are extremely overweight")
elif BMI <= 44.9 :
    print("You are obese")
else :
    print("You are extremely obese")
   

