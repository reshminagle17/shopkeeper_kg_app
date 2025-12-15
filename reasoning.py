def find_alternatives(requested_product, max_price, required_tags, preferred_brand, kg):
    products = kg["products"]
    category_similarity = kg["category_similarity"]

    if requested_product not in products:
        return []

    req = products[requested_product]
    req_category = req["category"]

    candidates = []

    # 1️⃣ Same category products
    for pid, p in products.items():
        if pid == requested_product:
            continue
        if p["category"] == req_category:
            candidates.append((pid, p, "same_category"))

    # 2️⃣ Similar category products
    for sim_cat in category_similarity.get(req_category, []):
        for pid, p in products.items():
            if p["category"] == sim_cat:
                candidates.append((pid, p, "similar_category"))

    results = []

    for pid, p, cat_relation in candidates:
        rules = []

        if not p["in_stock"]:
            continue
        if p["price"] > max_price:
            continue
        if not set(required_tags).issubset(set(p["attributes"])):
            continue
        if preferred_brand and p["brand"] != preferred_brand:
            continue

        # Rules
        rules.append(cat_relation)
        rules.append("all_required_tags_matched")

        if p["brand"] == req["brand"]:
            rules.append("same_brand")
        else:
            rules.append("different_brand")

        if p["price"] < req["price"]:
            rules.append("cheaper_option")

        results.append({
            "product": p["name"],
            "price": p["price"],
            "rules": rules
        })

    return results[:3]
