# Bonus: Duration

duration = int(input("Duration in seconds: "))

hours = duration // 3600
minutes = (duration % 3600) // 60
seconds = (duration % 3600) % 60

print(f"{hours} h {minutes:02d} min {seconds:02d} s")

