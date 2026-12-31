# Factorial and perfect square

def factorielle(n):
	if n < 0:
		return None
	result = 1
	for i in range(2, n + 1):
		result *= i
	return result


def est_carre_parfait(number):
  if number < 0:
    return False

  i = 0
  while i * i < number:
    i += 1

  return i * i == number
