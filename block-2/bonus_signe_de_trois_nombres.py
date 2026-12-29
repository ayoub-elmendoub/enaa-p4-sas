# Sign of three numbers

first_number = float(input("a : "))
second_number = float(input("b : "))
third_number = float(input("c : "))

if first_number == 0 or second_number == 0 or third_number == 0:
  print("nul")
else:
  negative_count = 0

  if first_number < 0:
    negative_count = negative_count + 1
  if second_number < 0:
    negative_count = negative_count + 1
  if third_number < 0:
    negative_count = negative_count + 1

  if negative_count == 1 or negative_count == 3:
    print("négatif")
  else:
    print("positif")

