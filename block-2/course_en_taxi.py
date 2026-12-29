# Course by taxi

meter_price = float(input("Prix au compteur : "))
hour = int(input("Heure (0 à 23) : "))

if meter_price < 0 or hour < 0 or hour > 23:
	print("Erreur : prix négatif ou heure invalide.")
else:
  if hour >= 20 or hour < 6:
    total_price = meter_price * 1.5
  else:
    total_price = meter_price

  print(f"À payer : {total_price:.2f} DH")

