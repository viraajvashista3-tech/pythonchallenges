numerator = int(input("What would you like the numerator to be? :"))
denominator = int(input("What would you like the denominator to be? :"))
if denominator == 0:
    print("Sorry that wont work")
elif (numerator%denominator) == 0:
    print(numerator, "is divisible by" ,denominator)
else:
    print(numerator, "is not divisible by" ,denominator)