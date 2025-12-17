size = input('Enter pizza size (small or large): '). lower()
toppings = int(input('How many extra toppings do you want?'))
distance = float(input('Enter delivery distance in miles: '))

if  size == 'small':
    base_price = 8
else:
    base_price = 12
    
toppings_cost = toppings * 1


if distance <= 5:
    delivery_fee = 2
else: 
    delivery_fee = 2 + (distance - 5) * 1
    
total_cost = base_price + toppings_cost + delivery_fee

print("\n--- Order Summary ---")
print(f"Pizza size: {size.capitalize()} (${base_price:.2f})")
print(f"Extra toppings: {toppings} (${toppings_cost:.2f})")
print(f"Delivery fee: ${delivery_fee:.2f}")
print(f"Total cost: ${total_cost:.2f}")