# Sum from 1 to N

n = int(input("N : "))

total_sum = 0
counter = 1

while counter <= n:
  total_sum = total_sum + counter
  counter += 1

print("Somme :", total_sum)

