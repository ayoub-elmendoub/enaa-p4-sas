# 1. even or odd,
number = int(input("Give a number: "))
print("pair" if number % 2 == 0 else "impair")

# 2. Predict Age
# 17 => "mineur"
# 18 => "majeur"
# 19 => "majeur"

# 3. Conditions order
note = 30
if note >= 10:
    print("passable")
elif note >= 14:
    print("bien")
else:
    print("non admis")

# The order in which we write conditions matters

# 4. Condition and its inverse Condition
# Condition
print(0 <= note and note <= 20)
# inverse
print(0 > note or note > 20)
