sales = [200, 450, 1200, 5000, 750, 3000, 150]

gst_prices = list(map(lambda price: price * 1.18, sales))

big_orders = list(filter(lambda sale: sale > 1000, sales))

print("Original Sales:")
print(sales)

print("\nGST Added:")
print(gst_prices)

print("\nBig Orders:")
print(big_orders)