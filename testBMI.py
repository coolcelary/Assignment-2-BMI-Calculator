from BMICalculator import calculateBMI, getBMICategory

def testBMICalculation():
    bmi = calculateBMI(5,10, 170)
    if round(bmi, 1) == 24.4:
        print("Pass: BMI Calculation Test")
    else:
        print("Fail: BMI Calculation Test")

def testUnderweight():
    result = getBMICategory(18.4)

    if result == "underweight":
        print("Pass: Underweight Test")
    else:
        print("Fail: Underweight Test")

def testNormalLowerBoundary():
    result = getBMICategory(18.5)

    if result == "normal weight":
        print("Pass: Normal weight lower boundary")
    else:
        print("Fail: Normal weight lower boundary")

def testNormalUpperBoundary():
    result = getBMICategory(24.9)

    if result == "normal weight":
        print("Pass: Normal weight upper boundary")
    else:
        print("Fail: Normal weight upper boundary")

def testOverweightLowerBoundary():
    result = getBMICategory(25.0)

    if result == "overweight":
        print("Pass: OVerweight lower boundary")
    else:
        print("Fail: Overweight lower boundary")

def testOverweightUpperBoundary():
    result = getBMICategory(29.9)

    if result == "overweight":
        print("Pass: Overweight upper boundary")
    else:
        print("Fail: Overweight upper boundary")

def testObese():
    result = getBMICategory(30.0)

    if result == "obese":
        print("Pass: Obese test")
    else:
        print("Fail: Obese test")

def runTests():

    print("\nTest Results\n")

    testBMICalculation()
    testUnderweight()
    testNormalLowerBoundary()
    testNormalUpperBoundary()
    testOverweightLowerBoundary()
    testOverweightUpperBoundary()
    testObese()


run_all_tests()