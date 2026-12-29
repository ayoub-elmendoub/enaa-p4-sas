# Bonus: Giving change

change = int(input("Change due: "))

fifty_bills, remainder = divmod(change, 50)
twenty_bills, remainder = divmod(remainder, 20)
ten_coins, remainder = divmod(remainder, 10)
five_coins, remainder = divmod(remainder, 5)
two_coins, remainder = divmod(remainder, 2)
one_coins, remainder = divmod(remainder, 1)

print(f"50 bills: {fifty_bills}")
print(f"20 bills: {twenty_bills}")
print(f"10 coins: {ten_coins}")
print(f"5 coins: {five_coins}")
print(f"2 coins: {two_coins}")
print(f"1 coins: {one_coins}")

