# Prime Numbers

def est_premier(number):
  if number < 2:
    return False
 
  divisor = 2
  while divisor * divisor <= number:
    if number % divisor == 0:
      return False
    divisor += 1
 
  return True


def compter_premiers(limit):
  count = 0
  current_number = 2
 
  while current_number <= limit:
    if est_premier(current_number):
      count += 1
    current_number += 1
 
  return count
