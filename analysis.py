with open("orders.csv") as f:
    totals = {}
    next(f)
    for line in f:
        parts = line.strip().split(",")
        product = parts[11]
        price = float(parts[13])
        qty = int(parts[14])
        disc = float(parts[15])
        sale = price * qty * (1 - disc / 100)
        totals[product] = totals.get(product, 0) + sale
    top5 = sorted(totals.items(), key=lambda x: x[1], reverse=True)[:5]
    for product, total in top5:
        print(product, total)