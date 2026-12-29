# Bonus: Water bill

volume = float(input("Volume en m³ : "))

if volume < 0:
  print("Erreur : le volume ne peut pas être négatif.")
else:
  if volume <= 6:
    total_price = volume * 2
  elif volume <= 20:
    total_price = (6 * 2) + ((volume - 6) * 5)
  else:
    total_price = (6 * 2) + (14 * 5) + ((volume - 20) * 8)

  print(f"À payer : {total_price:.2f} DH")

