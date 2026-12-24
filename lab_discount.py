# discount_lab.py - testing the function with six values
def discount_percent(subtotal):
 """Return the discount percent for a subtotal."""
 if subtotal >= 2_000_000:
  return 10
 elif subtotal >= 500_000:
  return 5
 else:
  return 0

print(discount_percent(300000))
print(discount_percent(499999))
print(discount_percent(500000))
print(discount_percent(1999999))
print(discount_percent(2000000))
print(discount_percent(5000000))
