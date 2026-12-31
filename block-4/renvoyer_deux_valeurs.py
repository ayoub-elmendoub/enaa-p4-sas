# Return two values

def calculation(a, b):
  sum = a + b
  diff = a - b
  return sum, diff


sum, diff = calculation(12, 5)
print(f"Somme : {sum}, Différence : {diff}")

sum_value, diff_value = calculation(5, 12)
print(f"Somme : {sum}, Différence : {diff}")

