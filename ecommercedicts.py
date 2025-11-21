inventory_dict = {"Laptop":45, "Monitor":9, "Keyboard":75, "Mouse":150, "Smartphone":60}
print(inventory_dict,"\n")
inventory_dict["Tablet"] = 20
inventory_dict["Mouse"] = 175
print("Updated inventory:", inventory_dict,"\n")
low_stock_products = [product for product, quantity in inventory_dict.items() if quantity < 10]
print(low_stock_products)
print("Products with stock less than 10:", low_stock_products, "\n")
del inventory_dict["Monitor"]
print("Inventory after removing discontinued product:", inventory_dict, "\n")
print("Product quantities:")
for product, quantity in inventory_dict.items():
  print(f"{product}: {quantity}")
print() 
