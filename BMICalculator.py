def calculateBMI(feet, inches, weight):
    total_inches = feet * 12 + inches
    bmi = (weight / (total_inches ** 2)) * 703
    return round(bmi, 1)

def getBMICategory(bmi):
    if bmi < 18.5:
        return "underweight"
    elif bmi <= 24.9:
        return "normal weight"
    elif bmi <= 29.9:
        return "overweight"
    else:
        return "obese"

def main():
    print("Welcome to BMI Calculator")

    feet = int(input("First enter your height in feet: "))
    inches = int(input("Now enter the inches left over: "))
    weight = float(input("Enter your weight in pounds: "))

    bmi = calculateBMI(feet, inches, weight)

    category = getBMICategory(bmi)

    print("BMI: ", bmi)
    print("Category: ", category)

if __name__ == "__main__":
    main()