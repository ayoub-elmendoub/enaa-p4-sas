# Bonus: Syracuse Sequel

number = int(input("Départ : "))
steps = 0
max_number = number

while number != 1:
  if number % 2 == 0:
    number = number // 2
  else:
    number = number * 3 + 1
 
  steps = steps + 1
 
  max_number = max(max_number, number)

print(f"{steps} étapes, maximum {max_number}")

