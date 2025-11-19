

# --- Input Section ---
strName = input("Enter the student's name: ")

# Whole-number test score inputs
intTest1 = int(input("Enter Test Score 1: "))
intTest2 = int(input("Enter Test Score 2: "))
intTest3 = int(input("Enter Test Score 3: "))
intTest4 = int(input("Enter Test Score 4: "))

# Ask if the lowest grade should be dropped
strDropLowest = input("Drop the lowest grade? (Y/N): ").upper()

# --- Validation Section ---
# Ensure no negative test scores
if intTest1 < 0 or intTest2 < 0 or intTest3 < 0 or intTest4 < 0:
    print("Test scores must be greater than 0.")
    raise SystemExit

# Ensure Drop Lowest input is only Y or N
if strDropLowest not in ("Y", "N"):
    print("Enter Y or N to Drop the Lowest Grade.")
    raise SystemExit

# --- Processing Section ---
# Determine if lowest grade should be dropped (no min() or lists)
if strDropLowest == "Y":
    # Compare scores to find lowest
    if intTest1 <= intTest2 and intTest1 <= intTest3 and intTest1 <= intTest4:
        fltAverage = (intTest2 + intTest3 + intTest4) / 3.0
    elif intTest2 <= intTest1 and intTest2 <= intTest3 and intTest2 <= intTest4:
        fltAverage = (intTest1 + intTest3 + intTest4) / 3.0
    elif intTest3 <= intTest1 and intTest3 <= intTest2 and intTest3 <= intTest4:
        fltAverage = (intTest1 + intTest2 + intTest4) / 3.0
    else:
        fltAverage = (intTest1 + intTest2 + intTest3) / 3.0
else:
    # Average all 4 scores
    fltAverage = (intTest1 + intTest2 + intTest3 + intTest4) / 4.0

# --- Letter Grade Determination ---
if fltAverage >= 97.0: strGrade = "A+"
elif fltAverage >= 94.0: strGrade = "A"
elif fltAverage >= 90.0: strGrade = "A-"
elif fltAverage >= 87.0: strGrade = "B+"
elif fltAverage >= 84.0: strGrade = "B"
elif fltAverage >= 80.0: strGrade = "B-"
elif fltAverage >= 77.0: strGrade = "C+"
elif fltAverage >= 74.0: strGrade = "C"
elif fltAverage >= 70.0: strGrade = "C-"
elif fltAverage >= 67.0: strGrade = "D+"
elif fltAverage >= 64.0: strGrade = "D"
elif fltAverage >= 60.0: strGrade = "D-"
else: strGrade = "F"

# --- Output Section ---
print("\n-------------------------------")
print("Grade Report for:", strName)
print("Average Score:", round(fltAverage, 1))
print("Letter Grade:", strGrade)
print("-------------------------------")
