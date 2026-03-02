# Task 1: Product Collections (Lists & Tuples)

products = ["Laptop", "Phone", "Headphones", "Keyboard", "Mouse", "Monitor"]
sample_product = ("Laptop", 75000, "Electronics")
print("Second product:", products[1])
print("Last product:", products[-1])

products.append("Tablet")
products.append("Smartwatch")
print("Updated product list:", products)

temp = list(sample_product)
temp[1] = 70000
sample_product = tuple(temp)

print("Updated sample product:", sample_product)


# -------------------------------
# Task 2: Categories (Sets)
# -------------------------------

categories = ["Electronics", "Electronics", "Accessories", "Accessories",
              "Accessories", "Electronics", "Electronics", "Electronics"]

categories_set = set(categories)
print("Unique categories:", categories_set)
categories_set.add("Gadgets")
categories_set.add("Electronics")

print("Updated categories:", categories_set)

# Check if category exists
print("Is 'Electronics' present?", "Electronics" in categories_set)

# Total unique categories
print("Total unique categories:", len(categories_set))


# -------------------------------
# Task 3: Product Pricing (Dictionary)
# -------------------------------

price_dict = {
    "Laptop": 75000,
    "Phone": 30000,
    "Headphones": 2000,
    "Keyboard": 1500,
    "Mouse": 800,
    "Monitor": 12000
}

# Add new product
price_dict["Tablet"] = 20000

# Update price
price_dict["Mouse"] = 900

# Remove product safely
product_to_remove = "Keyboard"

if product_to_remove in price_dict:
    del price_dict[product_to_remove]
else:
    print("Product not found")

print("Price Dictionary:", price_dict)

# Average price
avg_price = sum(price_dict.values()) / len(price_dict)
print("Average price:", avg_price)

# Product with max and min price
max_product = max(price_dict, key=price_dict.get)
min_product = min(price_dict, key=price_dict.get)

print("Highest price product:", max_product)
print("Lowest price product:", min_product)


# -------------------------------
# Task 4: Combined Operations
# -------------------------------

catalog = [
    ("Laptop", price_dict["Laptop"], "Electronics"),
    ("Phone", price_dict["Phone"], "Electronics"),
    ("Headphones", price_dict["Headphones"], "Accessories"),
    ("Mouse", price_dict["Mouse"], "Accessories"),
    ("Monitor", price_dict["Monitor"], "Electronics"),
    ("Tablet", price_dict["Tablet"], "Electronics")
]

print("Catalog:", catalog)

# Create category -> products dictionary
category_to_products = {}

for product, price, category in catalog:
    if category not in category_to_products:
        category_to_products[category] = []
    category_to_products[category].append(product)

print("Category to Products:", category_to_products)

# Category with maximum products
max_category = max(category_to_products, key=lambda x: len(category_to_products[x]))

print("Category with most products:", max_category)
print("Products in that category:", category_to_products[max_category])