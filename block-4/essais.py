# 1. function return value

# The function double_affiche(4) uses print() instead of return.
# print() only displays 8 on the screen, it does not send any value back to the program.


# 2. Triggering an AssertionError
def double(number):
  return number * 2

assert double(0) == 0
assert double(4) == 10  # False assertion (4 * 2 is 8, not 10)
assert double(-1) == -2
print("tout va bien")

# Output
# Traceback (most recent call last):
#  File "/home/holaco/projects/enaa-p4-sas/block-4/essais.py", line 12, in <module>
#    assert double(4) == 10  # False assertion (4 * 2 is 8, not 10)
#           ^^^^^^^^^^^^^^^
#AssertionError


# 3. Function mention(grade)
def mention(grade):
	if grade < 0 or grade > 20:
		return "Note invalide"
	elif grade >= 16:
		return "Très bien"
	elif grade >= 14:
		return "Bien"
	elif grade >= 12:
		return "Assez bien"
	elif grade >= 10:
		return "Passable"
	else:
		return "Non admis"

grade = float(input("Entrez une note sur 20 : "))
result = mention(grade)
print("Résultat :", result)
