# 1. Predict `n` and `total`
# n = 1, total = 1
# n = 2, total = 3
# n = 3, total = 6

# 2. Infinite loop
# Removing n = n + 1 creates an infinite loop.
# Pressing Ctrl+C sends a KeyboardInterrupt signal to Python to stop executing the script.

# 3. `continue` and `break` keywords
# 1
# 2
# 3
# 5
# 6
# 7
for n in range(1, 8):
  if n == 4:
    continue
  if n == 8:
    break
  print(n)

# 4. Go out with `break`
while True:
	if input("A Word: ") == 'stop':
		break
