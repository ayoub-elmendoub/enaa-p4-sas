# The mystery number

mystery_number = 37
attempts = 0
guess = 0

while guess != mystery_number:
  guess = int(input("Ton nombre : "))
  attempts += 1

  if guess < mystery_number:
    print("Trop grand")
  elif guess > mystery_number:
    print("Trop petit")
  else:
    print(f"Bravo, trouvé en {attempts} essais")

