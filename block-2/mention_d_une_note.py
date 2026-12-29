# Mention of a note

grade = float(input("Note sur 20 : "))

if grade < 0 or grade > 20:
  print("Note invalide")
elif grade >= 16:
  print("Très bien")
elif grade >= 14:
  print("Bien")
elif grade >= 12:
  print("Assez bien")
elif grade >= 10:
  print("Passable")
else:
  print("Non admis")
