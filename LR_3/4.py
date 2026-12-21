products = {
    "Ноутбук": {"price": 50000, "sold": 15},
    "Мышь": {"price": 1000, "sold": 45},
    "Клавиатура": {"price": 2500, "sold": 30},
    "Монитор": {"price": 30000, "sold": 8}
}

best_selling_item = ""
max_sold = -1

total_revenue = 0

top_revenue_item = ""
max_revenue = -1

for name, info in products.items():
    if info["sold"] > max_sold:
        max_sold = info["sold"]
        best_selling_item = name
        
    item_revenue = info["price"] * info["sold"]
    total_revenue += item_revenue
    
    if item_revenue > max_revenue:
        max_revenue = item_revenue
        top_revenue_item = name

print(f"Самый продаваемый товар: {best_selling_item}")
print(f"Общая выручка магазина: {total_revenue}")
print(f"Товар с наибольшей выручкой: {top_revenue_item}")
