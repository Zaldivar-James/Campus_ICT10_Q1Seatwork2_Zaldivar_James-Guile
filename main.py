from pyscript import display

# String
store_name = "Deux Magots"
owner = "James Zaldivar" 

# Integer
year_founded = 2025


# Tuple
business_hours = ("8:00 AM", "7:00 PM")

# List
menu_items = ["Espresso", "Ceaser Salad", "Hot Chocolate", "French Fries", "Sheer Cake Attack Special", "Water", "Squid Ink Pasta"]
items_price = [90, 120, 80, 55, 170, 15, 250]


# Display Store Info
display(store_name, target="storeName")
display(f"Founded By {owner}", target="ownerName")
display(f"Since {year_founded}", target="yearFounded")
display(f"Open: {business_hours[0]} - {business_hours[1]}", target="storeHours")                                                                     

# Display Items
display(menu_items[0], target="item1")
display(menu_items[1], target="item2")
display(menu_items[2], target="item3")
display(menu_items[3], target="item4")
display(menu_items[4], target="item5")
display(menu_items[5], target="item6")
display(menu_items[6], target="item7")

# Display Prices
display(f"₱{items_price[0]}", target="php1")
display(f"₱{items_price[1]}", target="php2")
display(f"₱{items_price[2]}", target="php3")
display(f"₱{items_price[3]}", target="php4")
display(f"₱{items_price[4]}", target="php5")
display(f"₱{items_price[5]}", target="php6")
display(f"₱{items_price[6]}", target="php7")
